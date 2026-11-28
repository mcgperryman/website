import { useEffect } from 'react';
import site from '../data/site';

interface SEOProps {
  title?: string;
  description?: string;
  article?: { url: string; author: string };
  noIndex?: boolean;
}

export default function SEO({ title, description, article, noIndex = false }: SEOProps) {
  useEffect(() => {
    const fullTitle = title ? `${title} | ${site.title}` : site.title;
    const fullDescription = description ?? site.description;
    document.title = fullTitle;
    const meta = document.querySelector('meta[name="description"]');
    if (meta) {
      meta.setAttribute('content', fullDescription);
    } else {
      const element = document.createElement('meta');
      element.name = 'description';
      element.content = fullDescription;
      document.head.appendChild(element);
    }
    const cleanup: Array<() => void> = [];
    const setMeta = (attribute: 'name' | 'property', key: string, value: string) => {
      const existing = document.querySelector<HTMLMetaElement>(`meta[${attribute}="${key}"]`);
      const element = existing ?? document.createElement('meta');
      const previous = element.getAttribute('content');
      element.setAttribute(attribute, key);
      element.content = value;
      if (!existing) document.head.appendChild(element);
      cleanup.push(() => {
        if (!existing) element.remove();
        else if (previous === null) element.removeAttribute('content');
        else element.content = previous;
      });
    };
    if (article) {
      setMeta('property', 'og:title', fullTitle);
      setMeta('property', 'og:description', fullDescription);
      setMeta('property', 'og:type', 'article');
      setMeta('property', 'og:url', article.url);
      setMeta('property', 'og:site_name', site.title);
      setMeta('name', 'author', article.author);
    }
    if (noIndex) setMeta('name', 'robots', 'noindex, nofollow');
    return () => cleanup.forEach(restore => restore());
  }, [title, description, article?.url, article?.author, noIndex]);

  return null;
}
