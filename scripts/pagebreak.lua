-- Convertit les sauts de page Markdown/LaTeX en vrais sauts de page DOCX.

local pagebreak = '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'

function RawBlock(el)
  if FORMAT:match('docx') and el.format == 'tex'
      and el.text:match('^\\%s*newpage%s*$') then
    return pandoc.RawBlock('openxml', pagebreak)
  end
end

-- Centre dans Word les blocs « ::: {.center} » (titre et auteur du résumé).
function Div(el)
  if FORMAT:match('docx') and el.classes:includes('center') then
    el.attributes['custom-style'] = 'Centre'
    return el
  end
end
