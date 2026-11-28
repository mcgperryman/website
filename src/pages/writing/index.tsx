import ArticleCard from '../../components/ArticleCard';
import Section from '../../components/Section';
import writing, { pokemonArticle } from '../../data/writing';

export default function WritingIndexPage() {
  const publishedWriting = writing.filter((article) => article.published);
  const visibleWriting = import.meta.env.DEV ? [...publishedWriting, pokemonArticle] : publishedWriting;

  return (
    <>
      <Section title="Writing" description="Deep dives and engineering essays on predictive control and quant systems.">
        <div style={{ display: 'grid', gap: '1rem' }}>
          {visibleWriting.map((article) => <ArticleCard key={article.href ?? article.title} article={article} />)}
        </div>
      </Section>
    </>
  );
}
