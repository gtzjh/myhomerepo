-- Wrap citation text in an internal link to the corresponding bibliography entry.

local function link_for_citation(citation_id, content)
  if citation_id == nil or citation_id == "" then
    return nil
  end

  return pandoc.Link(content, "#ref-" .. citation_id)
end

local citation_sort_keys = {}
local numeric_citation_number_by_id = {}
local numeric_reference_id_by_number = {}
local pagebreak_marker_prefix = "latexdocx__pagebreak_"
local noindent_marker_prefix = "latexdocx__noindent_"
local noindent_style_name = "No Indent"
local citation_sort_keys_path = os.getenv("LATEX_DOCX_CITATION_SORT_KEYS")

if citation_sort_keys_path ~= nil and citation_sort_keys_path ~= "" then
  local handle = io.open(citation_sort_keys_path, "r")

  if handle ~= nil then
    for line in handle:lines() do
      local citation_id, sort_key = line:match("^(.-)\t(.*)$")
      if citation_id ~= nil and sort_key ~= nil then
        citation_sort_keys[citation_id] = sort_key
      end
    end

    handle:close()
  end
end

local function citation_metadata(citation_id)
  local sort_key = citation_sort_keys[citation_id]

  if sort_key == nil then
    return nil, nil
  end

  local author, encoded_year = sort_key:match("^([^|]*)|([^|]*)|")
  local year = encoded_year
  local numeric_year = tonumber(encoded_year)

  -- The Python sort map stores years in reverse order so cite clusters follow
  -- the CSL ordering. Decode that value before matching rendered citation text.
  if numeric_year ~= nil and numeric_year >= 0 and numeric_year <= 9999 then
    year = tostring(9999 - numeric_year)
  end

  return author, year
end

local function citation_sort_key(citation, fallback_index)
  local citation_id = citation and citation.id or nil

  if citation_id ~= nil and citation_sort_keys[citation_id] ~= nil then
    return citation_sort_keys[citation_id]
  end

  if citation_id ~= nil and citation_id ~= "" then
    return citation_id
  end

  return string.format("%08d", fallback_index or 0)
end

local function sort_citations(citations)
  local items = {}

  for index, citation in ipairs(citations) do
    items[index] = { citation = citation, index = index }
  end

  table.sort(items, function(left, right)
    local left_key = citation_sort_key(left.citation, left.index)
    local right_key = citation_sort_key(right.citation, right.index)

    if left_key == right_key then
      return left.index < right.index
    end

    return left_key < right_key
  end)

  local sorted = {}

  for index, item in ipairs(items) do
    sorted[index] = item.citation
  end

  return sorted
end

local function trim(text)
  local trimmed = text:gsub("^%s+", ""):gsub("%s+$", "")

  return trimmed
end

local function strip_wrapping_parentheses(text)
  local stripped = text

  if stripped:sub(1, 1) == "(" then
    stripped = stripped:sub(2)
  end

  if stripped:sub(-1) == ")" then
    stripped = stripped:sub(1, -2)
  end

  return stripped
end

local function split_citation_segments(text)
  local segments = {}

  for segment in text:gmatch("[^;]+") do
    table.insert(segments, trim(segment))
  end

  return segments
end

local function expand_compressed_year_segments(segments)
  local expanded_segments = {}
  local year_pattern = "%f[%d][12][90]%d%d%f[%D]"

  for _, segment in ipairs(segments) do
    local years = {}
    local first_year_start = nil
    local search_start = 1

    while true do
      local year_start, year_end = segment:find(year_pattern, search_start)

      if year_start == nil then
        break
      end

      first_year_start = first_year_start or year_start
      table.insert(years, segment:sub(year_start, year_end))
      search_start = year_end + 1
    end

    if #years > 1 and first_year_start ~= nil then
      local prefix = trim(segment:sub(1, first_year_start - 1))

      if prefix ~= "" then
        for _, year in ipairs(years) do
          table.insert(expanded_segments, prefix .. " " .. year)
        end
      else
        table.insert(expanded_segments, segment)
      end
    else
      table.insert(expanded_segments, segment)
    end
  end

  return expanded_segments
end

local function text_to_inlines(text)
  local inlines = {}
  local first = true

  for word in text:gmatch("%S+") do
    if not first then
      table.insert(inlines, pandoc.Space())
    end

    table.insert(inlines, pandoc.Str(word))
    first = false
  end

  return inlines
end

local function segment_years(segment)
  local years = {}
  for year in segment:gmatch("%f[%d][12][90]%d%d%f[%D]") do
    years[year] = true
  end
  return years
end

local function normalize_match_text(text)
  -- Keep the source file ASCII while folding the accented characters present
  -- in the manuscript's rendered author names.
  local replacements = {
    ["\195\129"] = "a", ["\195\161"] = "a",
    ["\195\137"] = "e", ["\195\169"] = "e",
    ["\195\141"] = "i", ["\195\173"] = "i",
    ["\195\147"] = "o", ["\195\179"] = "o",
    ["\195\154"] = "u", ["\195\186"] = "u",
    ["\195\177"] = "n", ["\195\145"] = "n",
    ["\226\128\153"] = "'", ["\226\128\152"] = "'",
    ["\226\128\147"] = "-", ["\226\128\148"] = "-",
  }

  for source, replacement in pairs(replacements) do
    text = text:gsub(source, replacement)
  end

  return text:lower():gsub("[^a-z0-9]", "")
end

local function segment_matches_citation(segment, citation)
  local citation_id = citation and citation.id
  local author, year = citation_metadata(citation_id)

  if author == nil or year == nil then
    return false
  end

  local years = segment_years(segment)
  if not years[year] then
    return false
  end

  local normalized_segment = normalize_match_text(segment)
  local normalized_author = normalize_match_text(author)
  return normalized_author ~= ""
    and normalized_segment:find(normalized_author, 1, true) ~= nil
end

local function append_linked_citations(inlines, citations, segments)
  local matched_citations = {}
  local used = {}

  for segment_index, segment in ipairs(segments) do
    for citation_index, citation in ipairs(citations) do
      if not used[citation_index] and segment_matches_citation(segment, citation) then
        matched_citations[segment_index] = citation
        used[citation_index] = true
        break
      end
    end

    if matched_citations[segment_index] == nil then
      local years = segment_years(segment)
      for citation_index, citation in ipairs(citations) do
        local _, year = citation_metadata(citation and citation.id)
        if not used[citation_index] and year ~= nil and years[year] then
          matched_citations[segment_index] = citation
          used[citation_index] = true
          break
        end
      end
    end
  end

  for index, segment in ipairs(segments) do
    local citation = matched_citations[index]
    if citation == nil then
      return false
    end

    local citation_id = citation and citation.id
    local citation_link = link_for_citation(citation_id, text_to_inlines(segment))

    if citation_link == nil then
      return false
    end

    if index > 1 then
      table.insert(inlines, pandoc.Str("; "))
    end

    table.insert(inlines, citation_link)
  end

  return true
end

local function has_class(element, class_name)
  for _, candidate in ipairs(element.classes or {}) do
    if candidate == class_name then
      return true
    end
  end
  return false
end

local function collect_numeric_bibliography_entry(el)
  if not has_class(el, "csl-entry") or el.identifier == nil or el.identifier == "" then
    return nil
  end

  local citation_number = nil
  el:walk({
    Span = function(span)
      if citation_number == nil and has_class(span, "csl-left-margin") then
        citation_number = pandoc.utils.stringify(span):match("^%s*(%d+)%.?%s*$")
      end
      return nil
    end,
  })

  if citation_number == nil then
    return nil
  end

  local citation_id = el.identifier:gsub("^ref%-", "", 1)
  numeric_citation_number_by_id[citation_id] = citation_number
  numeric_reference_id_by_number[citation_number] = el.identifier
  return nil
end

-- citation-number collapse (see pnas.csl) joins runs of 3+ consecutive
-- numbers with a dash; accept the ASCII hyphen and the en/em dash bytes
-- citeproc actually emits.
local numeric_range_dashes = { "\226\128\147", "\226\128\148", "-" }

local function match_numeric_range_dash(content, position)
  for _, dash in ipairs(numeric_range_dashes) do
    if content:sub(position, position + #dash - 1) == dash then
      return dash
    end
  end
  return nil
end

local function parenthesized_numeric_cluster(text)
  if text:sub(1, 1) ~= "(" or text:sub(-1) ~= ")" then
    return nil
  end

  local content = text:sub(2, -2)
  local visible = {}
  local covered = {}
  local cursor = 1

  while true do
    local left_start, left_end = content:find("%d+", cursor)
    if left_start == nil then
      break
    end

    local separator = content:sub(cursor, left_start - 1)
    if #visible == 0 then
      if not separator:match("^%s*$") then
        return nil
      end
    elseif not separator:match("^%s*,%s*$") then
      return nil
    end

    local left = content:sub(left_start, left_end)
    cursor = left_end + 1

    local dash = match_numeric_range_dash(content, cursor)
    if dash == nil then
      table.insert(visible, left)
      table.insert(covered, left)
    else
      local right_start, right_end = content:find("^%d+", cursor + #dash)
      if right_start == nil then
        return nil
      end

      local right = content:sub(right_start, right_end)
      if tonumber(right) <= tonumber(left) then
        return nil
      end

      table.insert(visible, left)
      table.insert(visible, right)
      for value = tonumber(left), tonumber(right) do
        table.insert(covered, tostring(value))
      end
      cursor = right_end + 1
    end
  end

  if #visible == 0 or not content:sub(cursor):match("^%s*$") then
    return nil
  end
  return visible, covered
end

local function link_numeric_citation(el)
  local rendered_text = pandoc.utils.stringify(el.content)
  local visible_numbers, covered_numbers = parenthesized_numeric_cluster(rendered_text)
  if visible_numbers == nil or #covered_numbers ~= #el.citations then
    return nil
  end

  local cited_reference_by_number = {}
  for _, citation in ipairs(el.citations) do
    local citation_id = citation and citation.id or nil
    local citation_number = citation_id and numeric_citation_number_by_id[citation_id] or nil
    local reference_id = citation_number and numeric_reference_id_by_number[citation_number] or nil
    if citation_number == nil or reference_id == nil then
      return nil
    end
    cited_reference_by_number[citation_number] = reference_id
  end

  for _, covered_number in ipairs(covered_numbers) do
    if cited_reference_by_number[covered_number] == nil then
      return nil
    end
  end

  local linked_numbers = 0
  local transformed = pandoc.Inlines(el.content):walk({
    Str = function(str)
      local content = {}
      local cursor = 1
      while true do
        local number_start, number_end = str.text:find("%d+", cursor)
        if number_start == nil then
          break
        end
        if number_start > cursor then
          table.insert(content, pandoc.Str(str.text:sub(cursor, number_start - 1)))
        end
        local visible_number = str.text:sub(number_start, number_end)
        local reference_id = cited_reference_by_number[visible_number]
        if reference_id == nil then
          return nil
        end
        table.insert(
          content,
          pandoc.Link({ pandoc.Str(visible_number) }, "#" .. reference_id)
        )
        linked_numbers = linked_numbers + 1
        cursor = number_end + 1
      end
      if linked_numbers == 0 or cursor <= #str.text then
        table.insert(content, pandoc.Str(str.text:sub(cursor)))
      end
      return content
    end,
  })

  if linked_numbers ~= #visible_numbers then
    return nil
  end
  return transformed
end

local function link_citation(el)
  if el.citations == nil or #el.citations == 0 then
    return nil
  end

  local numeric_links = link_numeric_citation(el)
  if numeric_links ~= nil then
    return numeric_links
  end

  if #el.citations == 1 then
    local first_citation = el.citations[1]
    local citation_id = first_citation and first_citation.id

    return link_for_citation(citation_id, el.content)
  end

  local citations = sort_citations(el.citations)

  local rendered_text = pandoc.utils.stringify(el.content)
  local segments = split_citation_segments(strip_wrapping_parentheses(rendered_text))

  local inlines = { pandoc.Str("(") }

  if #segments == #citations and append_linked_citations(inlines, citations, segments) then
    table.insert(inlines, pandoc.Str(")"))

    return inlines
  end

  segments = expand_compressed_year_segments(segments)
  inlines = { pandoc.Str("(") }

  if #segments ~= #citations or not append_linked_citations(inlines, citations, segments) then
    return nil
  end

  table.insert(inlines, pandoc.Str(")"))

  return inlines
end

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

local function style_bibliography_entry(el)
  if has_class(el, "csl-entry") then
    return pandoc.Div(
      el.content,
      pandoc.Attr(el.identifier, el.classes, { ["custom-style"] = "Bibliography" })
    )
  end
  return nil
end

-- A manual LaTeX figure counter can leave a duplicate empty label Span beside
-- the image.  Pandoc then writes a layout table instead of a simple picture.
-- Normalize only single-image figures containing that redundant label and
-- whitespace; retain the outer identifier, caption, and image attributes.
local function normalize_figure_label(el)
  if FORMAT ~= "docx" or el.identifier == "" then
    return nil
  end
  local picture = nil
  local found_label = false
  for _, block in ipairs(el.content) do
    if block.t ~= "Para" and block.t ~= "Plain" then
      return nil
    end
    for _, inline in ipairs(block.content) do
      if inline.t == "Image" and picture == nil then
        picture = inline
      elseif inline.t == "Span"
        and inline.identifier == el.identifier
        and inline.attributes.label == el.identifier
        and #inline.content == 0 then
        found_label = true
      elseif inline.t ~= "Space" and inline.t ~= "SoftBreak" then
        return nil
      end
    end
  end
  if not found_label or picture == nil then
    return nil
  end
  el.content = { pandoc.Plain({ picture }) }
  return el
end

-- Some DOCX writers omit Figure identifiers. Div identifiers are written as
-- bookmarks. Move the target without changing the picture or caption layout.
local function preserve_figure_target(el)
  if FORMAT ~= "docx" or el.identifier == "" then
    return nil
  end
  local identifier = el.identifier
  el.identifier = ""
  local function clear_duplicate(child)
    if child.identifier == identifier then
      child.identifier = ""
      return child
    end
  end
  el = el:walk({
    Span = clear_duplicate, Image = clear_duplicate, Div = clear_duplicate,
    Header = clear_duplicate, Table = clear_duplicate,
    CodeBlock = clear_duplicate, Figure = clear_duplicate,
  })
  return pandoc.Div({ el }, pandoc.Attr(identifier))
end

local function ends_in_text(el)
  if el == nil then
    return false
  end
  if el.t == "Str" then
    return el.text:match("[%w]$") ~= nil
  end
  if el.t == "Strong" or el.t == "Emph" or el.t == "Span"
    or el.t == "Link" or el.t == "SmallCaps" then
    return ends_in_text(el.content[#el.content])
  end
  return false
end

-- A script-only math object has no base in OMML. Convert only simple numeric
-- text scripts; explicit empty bases, complex scripts and real math stay intact.
local warned_scripts = {}
local function normalize_text_scripts(inlines)
  if FORMAT ~= "docx" then
    return nil
  end
  for index, el in ipairs(inlines) do
    if el.t == "Math" and el.mathtype == "InlineMath" then
      local text = el.text:match("^%s*(.-)%s*$")
      local operator, number = text:match("^([_^])(%d)$")
      if operator == nil then
        operator, number = text:match("^([_^]){([+-]?%d+)}$")
      end
      if operator ~= nil and ends_in_text(inlines[index - 1]) then
        -- Preserve the mathematical minus glyph when a signed script becomes text.
        local content = { pandoc.Str((number:gsub("^%-", "\226\136\146"))) }
        inlines[index] = operator == "_"
          and pandoc.Subscript(content) or pandoc.Superscript(content)
      elseif (text:match("^[_^]") or text:match("^%{%}%s*[_^]"))
        and not warned_scripts[text] then
        io.stderr:write("[WARNING] Preserved script-only math for review: " .. text .. "\n")
        warned_scripts[text] = true
      end
    end
  end
  return inlines
end

-- Export ordered lists as native Word bullet lists; preserve items and nesting.
local function use_bullet_list(el)
  if FORMAT == "docx" then
    return pandoc.BulletList(el.content)
  end
  return nil
end

return {
  { OrderedList = use_bullet_list },
  { Figure = normalize_figure_label, Inlines = normalize_text_scripts },
  { Figure = preserve_figure_target },
  { Div = collect_numeric_bibliography_entry },
  { Cite = link_citation, Div = restore_pagebreak, Para = restore_noindent },
  { Div = style_bibliography_entry },
}
