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

local function parenthesized_numeric_cluster(text)
  if text:sub(1, 1) ~= "(" or text:sub(-1) ~= ")" then
    return nil
  end

  local content = text:sub(2, -2)
  local numbers = {}
  local cursor = 1
  while true do
    local number_start, number_end = content:find("%d+", cursor)
    if number_start == nil then
      break
    end

    local separator = content:sub(cursor, number_start - 1)
    if #numbers == 0 then
      if not separator:match("^%s*$") then
        return nil
      end
    elseif not separator:match("^%s*,%s*$") then
      return nil
    end

    table.insert(numbers, content:sub(number_start, number_end))
    cursor = number_end + 1
  end

  if #numbers == 0 or not content:sub(cursor):match("^%s*$") then
    return nil
  end
  return numbers
end

local function link_numeric_citation(el)
  local rendered_text = pandoc.utils.stringify(el.content)
  local visible_numbers = parenthesized_numeric_cluster(rendered_text)
  if visible_numbers == nil or #visible_numbers ~= #el.citations then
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

  for _, visible_number in ipairs(visible_numbers) do
    if cited_reference_by_number[visible_number] == nil then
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

local function style_bibliography_entry(el)
  if has_class(el, "csl-entry") then
    return pandoc.Div(
      el.content,
      pandoc.Attr(el.identifier, el.classes, { ["custom-style"] = "Bibliography" })
    )
  end
  return nil
end

-- The CSL renders the et-al term from the document locale, so English entries
-- in a Chinese manuscript show "等". Swap it for "et al." per entry language.
local CHINESE_ET_AL_PATTERN = "^\231\173\137([%p]*)$"
local ENGLISH_ET_AL = "et al."

local function is_english_language(language)
  return language ~= nil and language:lower():match("^en") ~= nil
end

local function first_author_family(reference)
  local authors = reference.author or reference.editor
  if authors == nil or authors[1] == nil then
    return nil
  end
  local family = authors[1].family or authors[1].literal
  if family == nil then
    return nil
  end
  return pandoc.utils.stringify(family)
end

local function localize_et_al_str(str)
  local trailing = str.text:match(CHINESE_ET_AL_PATTERN)
  if trailing == nil then
    return nil
  end
  -- "等." becomes "et al." rather than "et al.."
  local suffix = trailing:gsub("^%.", "", 1)
  return pandoc.Str(ENGLISH_ET_AL .. suffix)
end

local function localize_et_al_inlines(inlines)
  return pandoc.Inlines(inlines):walk({ Str = localize_et_al_str })
end

local function localize_et_al_blocks(blocks)
  -- Citeproc wraps names in a Span and emits the following "." outside it, so
  -- track the previous leaf in document order to avoid rendering "et al..".
  local previous_ends_with_et_al = false
  return blocks:walk({
    Str = function(str)
      local localized = localize_et_al_str(str) or str
      if previous_ends_with_et_al and localized.text:sub(1, 1) == "." then
        localized.text = localized.text:sub(2)
      end
      previous_ends_with_et_al = localized.text:sub(-#ENGLISH_ET_AL) == ENGLISH_ET_AL
      return localized
    end,
    Space = function()
      previous_ends_with_et_al = false
      return nil
    end,
  })
end

local function english_citation_in_segment(segment_text, citations, english_family_by_id)
  for _, citation in ipairs(citations) do
    local family = english_family_by_id[citation.id]
    if family ~= nil and family ~= "" and segment_text:find(family, 1, true) ~= nil then
      return true
    end
  end
  return false
end

local function localize_cite(el, english_family_by_id)
  -- Citeproc renders "A 等, 2013; B 等, 2023" as flat inlines, so split the
  -- cluster at ";" and localize only segments naming an English first author.
  local segments = { {} }
  for _, inline in ipairs(el.content) do
    table.insert(segments[#segments], inline)
    if inline.t == "Str" and inline.text:find(";", 1, true) ~= nil then
      table.insert(segments, {})
    end
  end

  local content = pandoc.Inlines({})
  for _, segment in ipairs(segments) do
    local segment_text = pandoc.utils.stringify(segment)
    if english_citation_in_segment(segment_text, el.citations, english_family_by_id) then
      content:extend(localize_et_al_inlines(segment))
    else
      content:extend(segment)
    end
  end
  el.content = content
  return el
end

local function localize_et_al(doc)
  local english_family_by_id = {}
  local english_reference_ids = {}
  for _, reference in ipairs(pandoc.utils.references(doc)) do
    local language = reference.language and pandoc.utils.stringify(reference.language)
    if is_english_language(language) then
      english_reference_ids["ref-" .. reference.id] = true
      english_family_by_id[reference.id] = first_author_family(reference) or ""
    end
  end

  return doc:walk({
    Cite = function(el)
      return localize_cite(el, english_family_by_id)
    end,
    Div = function(el)
      if has_class(el, "csl-entry") and english_reference_ids[el.identifier] then
        el.content = localize_et_al_blocks(el.content)
        return el
      end
      return nil
    end,
  })
end

return {
  { Pandoc = localize_et_al },
  { Div = collect_numeric_bibliography_entry },
  { Cite = link_citation },
  { Div = style_bibliography_entry },
}
