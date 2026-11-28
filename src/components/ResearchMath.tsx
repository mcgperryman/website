import katex from 'katex';
import 'katex/dist/katex.min.css';

// Only repository-authored LaTeX is passed to this component. KaTeX's trust
// mode remains disabled; rendered MathML provides an accessible equivalent.
export default function ResearchMath({ children, block = false }: { children: string; block?: boolean }) {
  const html = katex.renderToString(children, {
    displayMode: block,
    throwOnError: true,
    trust: false,
    output: 'htmlAndMathml'
  });
  return block ? (
    <div className="research-equation" dangerouslySetInnerHTML={{ __html: html }} />
  ) : (
    <span dangerouslySetInnerHTML={{ __html: html }} />
  );
}
