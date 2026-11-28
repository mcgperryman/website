import { Link } from 'react-router-dom';
import { useEffect, useRef, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import type { Root } from 'mdast';
import hljs from 'highlight.js/lib/core';
import python from 'highlight.js/lib/languages/python';
import Math from '../../components/ResearchMath';
import site from '../../data/site';
import { pokemonArticle } from '../../data/writing';
import content from '../../content/writing/pokemon-coupon-collector.md?raw';
import results from '../../content/writing/pokemon-coupon-collector-results.json';
import baselineHistogram from '../../assets/writing/pokemon-coupon-collector/baseline-histogram.png';
import convergenceFigure from '../../assets/writing/pokemon-coupon-collector/convergence-confidence-zoom.png';
import comparisonFigure from '../../assets/writing/pokemon-coupon-collector/model-comparison.png';
import comparisonFigureMobile from '../../assets/writing/pokemon-coupon-collector/model-comparison-mobile.png';
import completionCdf from '../../assets/writing/pokemon-coupon-collector/completion-cdf.png';
import completionCdfMobile from '../../assets/writing/pokemon-coupon-collector/completion-cdf-mobile.png';
import gengarCard from '../../assets/writing/pokemon-coupon-collector/cards/gengar.jpg';
import lugiaCard from '../../assets/writing/pokemon-coupon-collector/cards/lugia.jpg';
import '../../styles/technical-article.css';

hljs.registerLanguage('python', python);
const formatPacks = new Intl.NumberFormat('en-AU', { maximumFractionDigits: 0 }).format;

const notebookFigures: Record<string, { src: string; alt: string; mobileSrc?: string }> = {
  completion: { src: completionCdf, mobileSrc: completionCdfMobile, alt: 'Empirical cumulative completion probability against packs opened for 2,000 uniform and 2,000 nonuniform 196-card collections using all 30 observed Classic Collection counts, excluding RGB Mews. Both step curves rise from zero to 100 percent.' },
  baseline: { src: baselineHistogram, alt: 'Histogram of 2,000 uniform-model completion times, with a dashed mean line near 1,195 packs and a long right tail.' },
  convergence: { src: convergenceFigure, alt: 'Running mean of baseline completion times across 2,000 simulations, with an approximate 95 percent confidence interval. The y-axis is zoomed to 1,100–1,300 packs; early values outside the range are clipped.' },
  comparison: { src: comparisonFigure, mobileSrc: comparisonFigureMobile, alt: 'Density-normalised step histograms with identical bins for 2,000 uniform and 2,000 nonuniform collections using all 30 observed Classic Collection counts. Solid black and dashed grey distinguish the models.' }
};

// Number display blocks in Markdown order, resetting at each major section.
// AST metadata keeps labels stable across React StrictMode renders.
function remarkEquationNumbers() {
  return (tree: Root) => {
    let section = 0;
    let equation = 0;
    for (const node of tree.children) {
      if (node.type === 'heading' && node.depth === 2) {
        section += 1;
        equation = 0;
      }
      if (node.type === 'code' && node.lang === 'math' && section > 0) {
        node.data = {
          ...node.data,
          hProperties: {
            ...node.data?.hProperties,
            'data-equation-label': `${section}.${++equation}`
          }
        };
      }
    }
  };
}

const sections = [
  ['introduction', 'Introduction and Key Findings'],
  ['classical-coupon-collector', 'The Classical Coupon Collector Problem'],
  ['collecting-pikachu', 'Collecting all 30 Pikachu'],
  ['master-set', 'Extending to the Entire Master Set'],
  ['analytical-derivation', 'Analytical derivation'],
  ['monte-carlo', 'Monte Carlo simulation'],
  ['sensitivity-analysis', 'Sensitivity Analysis'],
  ['discussion', 'Discussion and Limitations'],
  ['conclusion', 'Conclusion'],
  ['appendix-and-code', 'References and Code']
] as const;

const analyticalSubsections = [
  { id: 'collection-process', title: 'Defining the Collection and Completion Time', heading: 'The collection process' },
  { id: 'missing-cards-inclusion-exclusion', title: 'Missing Cards and Inclusion–Exclusion', heading: 'From Missing Cards to Inclusion-Exclusion' },
  { id: 'six-slot-booster-model', title: 'The Six-Slot Booster Model', heading: 'Deriving the six-slot avoidance probability' }
] as const;

// Match Markdown headings deterministically, including in StrictMode.
export default function PokemonArticlePage() {
  const articleRef = useRef<HTMLDivElement>(null);
  const [desktop, setDesktop] = useState(false);
  const [contentsOpen, setContentsOpen] = useState(false);
  const [activeSection, setActiveSection] = useState<string>(sections[0][0]);
  const [activeSubsection, setActiveSubsection] = useState<string | null>(null);

  useEffect(() => {
    const media = window.matchMedia('(min-width: 1100px)');
    const updateDesktop = () => setDesktop(media.matches);
    updateDesktop();
    media.addEventListener('change', updateDesktop);

    const header = document.querySelector('#root > header');
    let offset = 96;
    let frame = 0;
    const updateActive = () => {
      frame = 0;
      const headings = sections.map(([id]) => document.getElementById(id));
      const current = headings.filter((heading) => heading && heading.getBoundingClientRect().top <= offset + 8).pop();
      setActiveSection(current?.id ?? sections[0][0]);
      const subsection = current?.id === 'analytical-derivation'
        ? analyticalSubsections.map(({ id }) => document.getElementById(id))
          .filter((heading) => heading && heading.getBoundingClientRect().top <= offset + 8).pop()
        : null;
      setActiveSubsection(subsection?.id ?? null);
    };
    const scheduleUpdate = () => {
      if (!frame) frame = requestAnimationFrame(updateActive);
    };
    const measureHeader = () => {
      offset = (header?.getBoundingClientRect().height ?? 80) + 16;
      articleRef.current?.style.setProperty('--article-toc-top', `${offset}px`);
      scheduleUpdate();
    };
    const observer = new ResizeObserver(measureHeader);
    if (header) observer.observe(header);
    measureHeader();
    window.addEventListener('scroll', scheduleUpdate, { passive: true });
    window.addEventListener('resize', measureHeader);
    return () => {
      media.removeEventListener('change', updateDesktop);
      observer.disconnect();
      window.removeEventListener('scroll', scheduleUpdate);
      window.removeEventListener('resize', measureHeader);
      cancelAnimationFrame(frame);
    };
  }, []);

  return (
    <div className="technical-article" ref={articleRef}>
      <div className="technical-article-backlinks">
        <Link className="text-link" to="/writing">All writing</Link>
        <Link to="/projects">Research projects</Link>
      </div>
      <div className="technical-article-heading">
        <p className="technical-article-meta">{pokemonArticle.category}</p>
        <h1>{pokemonArticle.title}</h1>
        <p className="technical-article-subtitle">{pokemonArticle.description}</p>
        <p className="technical-article-meta">{site.author}</p>
        <ul className="technical-article-tags" aria-label="Article topics">{pokemonArticle.tags.map(tag => <li key={tag}>{tag}</li>)}</ul>
      </div>

      <aside className="technical-key-results" aria-labelledby="key-results-heading">
        <h2 id="key-results-heading">Key findings</h2>
        <dl>
          <div><dt>Packs expected<span>Uniform model</span></dt><dd>{formatPacks(results.uniform.mean)}</dd></div>
          <div><dt>Packs expected<span>Nonuniform · all 30 counts</span></dt><dd>{formatPacks(results.nonuniform.mean)}</dd></div>
          <div><dt>Estimated increase<span>Model sensitivity</span></dt><dd>+{results.comparison.percent_increase.toFixed(2)}%</dd></div>
        </dl>
        <p>196-card collection, excluding three RGB Mews. Monte Carlo estimates under stated assumptions.</p>
      </aside>

      <aside className="technical-article-sidebar">
        <details className="technical-article-contents" open={desktop || contentsOpen}>
          <summary onClick={(event) => {
            event.preventDefault();
            if (!desktop) setContentsOpen((open) => !open);
          }}>On this page</summary>
          <nav aria-label="Article sections">
            <p className="technical-desktop-contents-title">On this page</p>
            <ul>{sections.map(([id, title]) => (
              <li key={id}>
                <a href={`#${id}`} aria-current={activeSection === id ? 'location' : undefined} onClick={() => setContentsOpen(false)}>{title}</a>
                {id === 'analytical-derivation' && (
                  <ul className="technical-toc-subsections" aria-label="Analytical Derivation subsections">
                    {analyticalSubsections.map(({ id: subsectionId, title: subsectionTitle }) => (
                      <li key={subsectionId}>
                        <a href={`#${subsectionId}`} aria-current={activeSubsection === subsectionId ? 'location' : undefined} onClick={() => setContentsOpen(false)}>{subsectionTitle}</a>
                      </li>
                    ))}
                  </ul>
                )}
              </li>
            ))}</ul>
          </nav>
        </details>
      </aside>

      <article className="prose technical-article-body" aria-label="Draft article content">
        <ReactMarkdown skipHtml remarkPlugins={[remarkGfm, remarkEquationNumbers]} components={{
          h2: ({ children }) => <h2 id={sections.find(([, title]) => title.toLowerCase() === String(children).toLowerCase())?.[0]}>{children}</h2>,
          h3: ({ children, node }) => <h3 id={node?.properties.id ? String(node.properties.id) : analyticalSubsections.find(({ heading }) => heading === String(children))?.id}>{children}</h3>,
          table: ({ children }) => <div className="technical-table-scroll" role="region" aria-label="Article table" tabIndex={0}><table>{children}</table></div>,
          pre: ({ children }) => <div className="technical-content-block">{children}</div>,
          img: ({ src, alt, title }) => <img src={src} alt={alt || 'Draft image: descriptive alt text required before publication'} title={title} loading="lazy" decoding="async" />,
          code: ({ className, children, node }) => {
            const value = String(children).trimEnd();
            if (className === 'language-classic-counts' && value === 'observed') return (
              <div className="technical-classic-counts">
                {[results.classic_counts.slice(0, 15), results.classic_counts.slice(15)].map((cards, index) => (
                  <table key={index} aria-label={`Observed Classic Collection counts, cards ${index * 15 + 1} to ${index * 15 + cards.length}`}>
                    <thead><tr><th scope="col">Card</th><th scope="col">Pulls</th></tr></thead>
                    <tbody>{cards.map(({ card, count }) => <tr key={card}><th scope="row">{card}</th><td>{count}</td></tr>)}</tbody>
                  </table>
                ))}
              </div>
            );
            if (className === 'language-cards' && value === 'classic-comparison') return (
              <aside className="technical-card-pair" aria-label="Classic Collection card examples">
                <div>
                  <figure>
                    <img src={gengarCard} alt="Gengar Prime, Classic Collection 94/102, with the 30th anniversary stamp" width={660} height={920} loading="lazy" decoding="async" />
                    <figcaption><a href="https://www.tcgplayer.com/product/716198/pokemon-me-30th-celebration-classic-collection-gengar-prime" target="_blank" rel="noreferrer">Gengar</a></figcaption>
                  </figure>
                  <figure>
                    <img src={lugiaCard} alt="Lugia, Classic Collection 149/147, with the 30th anniversary stamp" width={720} height={1000} loading="lazy" decoding="async" />
                    <figcaption><a href="https://www.tcgplayer.com/product/714386/pokemon-me-30th-celebration-classic-collection-lugia" target="_blank" rel="noreferrer">Lugia</a></figcaption>
                  </figure>
                </div>
                <p>Classic Collection Cards<br />TCGplayer</p>
              </aside>
            );
            if (!className && value.startsWith('math:')) return <Math>{value.slice(5)}</Math>;
            if (className === 'language-math') {
              const label = String(node?.properties['data-equation-label'] ?? '');
              return (
                <div className="technical-numbered-equation" id={label ? `equation-${label.replace('.', '-')}` : undefined}>
                  <div className="technical-equation-scroll" tabIndex={0} role="region" aria-label={`Equation ${label}; scroll horizontally if needed`}><Math block>{value}</Math></div>
                  <span className="technical-equation-label">({label})</span>
                </div>
              );
            }
            if (className === 'language-figure') return (
              <figure className="technical-figure-placeholder">
                <div>Figure placeholder · insert author-supplied asset</div>
                <figcaption>{value}</figcaption>
              </figure>
            );
            if (className === 'language-plot') {
              const [key, ...caption] = value.split('\n');
              if (key.trim() === 'intuition') return (
                <figure className="technical-coupon-intuition">
                  <div className="coupon-stages">
                    {[{ collected: 0, probability: '1', wait: 1 }, { collected: 15, probability: '1/2', wait: 2 }, { collected: 29, probability: '1/30', wait: 30 }].map(({ collected, probability, wait }) => (
                      <div className="coupon-stage" key={collected}>
                        <p className="coupon-stage-title">{collected} of 30 collected</p>
                        <div className="coupon-dot-grid" role="img" aria-label={`${collected} collected types shown as filled dots; ${30 - collected} missing types shown as hollow dots`}>
                          {Array.from({ length: 30 }, (_, index) => <span key={index} data-collected={index < collected} />)}
                        </div>
                        <dl>
                          <div><dt>New coupon:</dt><dd>{probability}</dd></div>
                          <div><dt>Mean wait:</dt><dd>{wait} {wait === 1 ? 'draw' : 'draws'}</dd></div>
                        </dl>
                      </div>
                    ))}
                  </div>
                  <figcaption>{caption.join('\n')}</figcaption>
                </figure>
              );
              const figure = notebookFigures[key.trim()];
              if (figure) return (
                <figure className="technical-notebook-figure">
                  <a href={figure.src} target="_blank" rel="noreferrer" aria-label={`Open full-size figure: ${figure.alt}`}>
                    {figure.mobileSrc ? (
                      <picture>
                        <source media="(max-width: 600px)" srcSet={figure.mobileSrc} />
                        <img src={figure.src} alt={figure.alt} loading="lazy" decoding="async" />
                      </picture>
                    ) : <img src={figure.src} alt={figure.alt} loading="lazy" decoding="async" />}
                  </a>
                  <figcaption>{caption.join('\n')}</figcaption>
                </figure>
              );
            }
            if (className === 'language-python') return (
              <div className="technical-code-block">
                <div className="technical-code-label">Python</div>
                <pre><code className="hljs language-python" dangerouslySetInnerHTML={{ __html: hljs.highlight(value, { language: 'python', ignoreIllegals: true }).value }} /></pre>
              </div>
            );
            return className ? <pre><code className={className}>{children}</code></pre> : <code>{children}</code>;
          }
        }}>{content}</ReactMarkdown>
      </article>
      <nav className="technical-article-footer" aria-label="Related pages">
        <Link to="/writing">More technical writing</Link>
        <Link to="/projects">Research and engineering projects</Link>
      </nav>
    </div>
  );
}
