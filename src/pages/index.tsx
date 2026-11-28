import { Link } from 'react-router-dom';
import ArticleCard from '../components/ArticleCard';
import Section from '../components/Section';
import writing from '../data/writing';

export default function HomePage() {
  const featuredWriting = writing.filter((article) => article.published && article.featured);

  return (
    <>
      <section style={{ marginBottom: '3rem', padding: '2rem', borderRadius: '1.25rem', background: 'rgba(255,255,255,0.03)', border: '1px solid rgba(255,255,255,0.08)' }}>
        <p style={{ margin: 0, color: '#5279C5', fontWeight: 700 }}>Control engineering, optimisation, and quantitative systems</p>
        <h1 style={{ margin: '1rem 0 0.75rem 0', fontSize: '3rem', lineHeight: 1.05 }}>Researching dynamical systems under uncertainty.</h1>
        <p style={{ maxWidth: '68ch', color: '#555555' }}>
          I am an <b>Electrical Engineer</b> and <b>Econometrician</b> working in <b>Advanced Process Control</b>, with a focus on stochastic dynamical systems.
          <br />
          I explore the intersection of mathematical modelling, optimisation and decision-making under uncertainty. 
        </p>
        <div style={{ display: 'flex', gap: '1.25rem', flexWrap: 'wrap', marginTop: '1.5rem' }}>
          <Link to="/projects" className="text-link">View projects →</Link>
          <Link to="/writing" className="text-link">Read writing →</Link>
        </div>
        <section aria-labelledby="selected-work-heading" style={{ marginTop: '2rem', paddingTop: '1.5rem', borderTop: '1px solid var(--border)' }}>
          <h2 id="selected-work-heading" style={{ margin: 0, fontSize: '0.875rem', fontWeight: 600, textTransform: 'uppercase' }}>Selected work</h2>
          <article style={{ marginTop: '2rem', paddingInline: '1rem' }}>
            <h3 style={{ margin: '0 0 0.5rem', fontSize: '1.25rem', lineHeight: 1.4 }}>Advancing the Herd Routes System with Explorations in Ergodic Control Theory</h3>
            <p style={{ margin: 0, fontSize: '1rem', lineHeight: 1.6 }}>Final-year research · Best Final Year Project Paper 2025</p>
            <p style={{ marginTop: '0.5rem', fontSize: '1rem', lineHeight: 1.6, color: '#555555' }}>
              An investigation into the Herd Routes System, exploring the application of ergodic control to pedestrian safety. The research extends the original framework and examines the dynamical behaviour of agents converging towards shared routes.
              </p>
            <div style={{ display: 'flex', gap: '1.125rem', flexWrap: 'wrap', marginTop: '1.125rem' }}>
              <Link to="/projects/herd-routes" className="text-link">Explore research →</Link>
            </div>
            
          </article>
        </section>
      </section>

      {featuredWriting.length > 0 ? (
        <Section title="Featured writing" description="Recent technical essays and practical system design notes.">
          <div style={{ display: 'grid', gap: '1rem' }}>
            {featuredWriting.map((article) => <ArticleCard key={article.href ?? article.title} article={article} />)}
          </div>
        </Section>
      ) : null}

    </>
  );
}
