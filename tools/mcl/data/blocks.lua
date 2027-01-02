-- The marks of a text (docs/text.md) for LaTeX, EPUB and web pages.
local latex = FORMAT:match('latex') ~= nil
local word = { page = 'Page' }

local scripts = { 'arab', 'deva', 'hani', 'abbr' }

local function raw(text) return pandoc.RawInline(latex and 'latex' or 'html', text) end
local function escape(text) return (text:gsub('&', '&amp;'):gsub('<', '&lt;'):gsub('"', '&quot;')) end

-- A note number, a page mark and a doubtful reading are commands of classics.sty.
local function wrap(command, content)
  local out = pandoc.List({ raw('\\' .. command .. '{') })
  out:extend(content)
  out:insert(raw('}'))
  return out
end

local function span(el)
  if el.classes:includes('pb') then
    local n = el.attributes.n
    if latex then return raw('\\classicspage{' .. n .. '}') end
    local id = word.prefix .. 'p' .. n:gsub('%W', '-')
    return raw(string.format('<span class="pb" id="%s" role="doc-pagebreak" aria-label="%s %s">%s</span>', id, word.page, escape(n), escape(n)))
  end
  if el.classes:includes('ab') then
    if latex then return el.content end
    return pandoc.Span(el.content, pandoc.Attr('', { 'ab' }, { title = el.attributes.o }))
  end
  if el.classes:includes('gap') then return pandoc.Str('[...]') end
  if latex then
    for class, command in pairs({ sc = 'textsc', doubt = 'classicsdoubt', supplied = 'classicssupplied', reading = 'classicsreading', note = 'classicsnote', stack = 'classicsstack', row = 'classicsrow' }) do
      if el.classes:includes(class) then return wrap(command, el.content) end
    end
    for _, script in ipairs(scripts) do
      if el.classes:includes(script) then return wrap('classics' .. script, el.content) end
    end
    if el.attributes.lang then return el.content end
  end
end

local function div(el)
  if not latex then return nil end
  if el.classes:includes('body') then
    local out = pandoc.List({ pandoc.RawBlock('latex', '\\begin{classicsbody}{' .. el.classes[2] .. '}') })
    out:extend(el.content)
    out:insert(pandoc.RawBlock('latex', '\\end{classicsbody}'))
    return out
  end
  for _, class in ipairs({ 'comm', 'state', 'notes', 'imprint', 'centered' }) do
    if el.classes:includes(class) then
      -- Our words in the book of an original have their own language, so that LaTeX divides them by its rules.
      local lang = el.attributes.lang and word.frame
      local out = pandoc.List({ pandoc.RawBlock('latex', '\\begin{classics' .. class .. '}' .. (lang and '\\begin{otherlanguage*}{' .. lang .. '}\\frenchspacing ' or '')) })
      out:extend(el.content)
      out:insert(pandoc.RawBlock('latex', (lang and '\\end{otherlanguage*}' or '') .. '\\end{classics' .. class .. '}'))
      return out
    end
  end
end

-- LaTeX starts to count the notes of the author again in each chapter. Some papers count them through all sections.
local function header(el)
  local first = el.attributes['data-first-note'] or el.attributes['first-note']
  if latex and first then
    return { el, pandoc.RawBlock('latex', '\\setcounter{footnote}{' .. (tonumber(first) - 1) .. '}') }
  end
end

-- Each line of a verse is a paragraph, so that the second part of a long line has an indent.
local function verse(el)
  if not latex then return nil end
  local out = pandoc.List({ pandoc.RawBlock('latex', '\\begin{classicsverse}') })
  for _, line in ipairs(el.content) do out:insert(pandoc.Para(line)) end
  out:insert(pandoc.RawBlock('latex', '\\end{classicsverse}'))
  return out
end

-- The arrow back to the text is for a screen. The font of the PDF does not have it.
local function link(el)
  if latex and el.classes:includes('back') then return {} end
end

local function meta(data)
  if data.page_word then word.page = pandoc.utils.stringify(data.page_word) end
  word.frame = data.frame_language and pandoc.utils.stringify(data.frame_language)
  word.prefix = data.id_prefix and pandoc.utils.stringify(data.id_prefix) or ''
end

-- A table with many columns has a smaller type and less space between the columns.
local function wide(el)
  if latex and #el.colspecs > 7 then
    return { pandoc.RawBlock('latex', '\\begingroup\\classicswide'), el, pandoc.RawBlock('latex', '\\endgroup') }
  end
end

return { { Meta = meta }, { Span = span, Div = div, Header = header, LineBlock = verse, Link = link, Table = wide } }
