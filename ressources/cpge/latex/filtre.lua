-- Div.classe -> environnement tcolorbox ; sinon contenu brut
local env = {th='boxth', df='boxdf', exm='boxexm', att='boxatt', meth='boxmeth',
  gl='boxgl', cex='boxcex', ['cr-intro']='boxintro', ['pc-ex']='boxex', pf='boxpf'}
function Div(d)
  for _, c in ipairs(d.classes) do
    local e = env[c]
    if e then
      return {pandoc.RawBlock('latex', '\\begin{'..e..'}'), d, pandoc.RawBlock('latex', '\\end{'..e..'}')}
    end
  end
end
function Span(s) return s.content end
