local pagebreak_marker_prefix = "latexdocx__pagebreak_"
local noindent_marker_prefix = "latexdocx__noindent_"
local noindent_style_name = "No Indent"

-- Pandoc's LaTeX reader discards \clearpage and \noindent.  The converters
-- replace active source commands in their temporary export copies with these
-- markers.  Keep this in the writer filter so no DOCX package surgery is
-- needed to recover the intended Word semantics.
local function restore_pagebreak(el)
  if el.identifier:sub(1, #pagebreak_marker_prefix) == pagebreak_marker_prefix then
    return pandoc.RawBlock(
      "openxml",
      '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'
    )
  end
  return nil
end

local function restore_noindent(el)
  local content = {}
  local found_marker = false
  for _, inline in ipairs(el.content) do
    if inline.t == "Span"
      and inline.identifier:sub(1, #noindent_marker_prefix) == noindent_marker_prefix then
      found_marker = true
    else
      table.insert(content, inline)
    end
  end
  if not found_marker then
    return nil
  end
  return pandoc.Div(
    { pandoc.Para(content) },
    pandoc.Attr("", {}, { ["custom-style"] = noindent_style_name })
  )
end

-- A label after a lone image becomes an empty Span with the same identifier
-- as its Figure.  Keep the Figure bookmark, but remove that duplicate marker
-- so the DOCX writer can emit a simple image paragraph instead of FigureTable.
local function simplify_labeled_image(el)
  if el.identifier == "" or #el.content ~= 1 then
    return nil
  end
  local block = el.content[1]
  if block.t ~= "Para" and block.t ~= "Plain" then
    return nil
  end
  local image = nil
  local found_label = false
  for _, inline in ipairs(block.content) do
    if inline.t == "Image" and image == nil then
      image = inline
    elseif inline.t == "Span"
      and inline.identifier == el.identifier
      and inline.attributes.label == el.identifier
      and #inline.content == 0
      and #inline.classes == 0 then
      for key, _ in pairs(inline.attributes) do
        if key ~= "label" then
          return nil
        end
      end
      found_label = true
    elseif inline.t ~= "Space" and inline.t ~= "SoftBreak" then
      return nil
    end
  end
  if image == nil or not found_label then
    return nil
  end
  block.content = pandoc.List({ image })
  el.content = pandoc.List({ block })
  return el
end

return { {
  Div = restore_pagebreak,
  Para = restore_noindent,
  Figure = simplify_labeled_image,
} }
