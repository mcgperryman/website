import { Link } from 'react-router-dom';
import projects from '../../data/projects';
import '../../styles/projects.css';

export default function ProjectsIndexPage() {
  const publishedProjects = projects.filter((project) => project.published);

  return (
    <div className="projects-page">
      <h1 className="section-heading">Projects</h1>
      <p className="page-intro">A collection of research and engineering projects exploring dynamical systems, optimisation, stochastic modelling, and feedback control.</p>
      {publishedProjects.map((project) => (
        <article className="project-entry" key={project.href}>
          {project.featured && <p className="section-eyebrow">Featured project</p>}
          <p className="project-meta">{[project.status, project.year, project.institution].filter(Boolean).join(' · ')}</p>
          <h2><Link className="card-title-link" to={project.href}>{project.title}</Link></h2>
          {project.authors && <p className="project-meta">{project.authors}</p>}
          {project.recognition && <p className="project-recognition">{project.recognition}</p>}
          <p>{project.description}</p>
          <ul className="project-topics" aria-label="Research topics">
            {project.tags.map((tag) => <li key={tag}>{tag}</li>)}
          </ul>
          <Link className="text-link" to={project.href}>{project.status === 'Research' ? 'Explore research' : 'Explore project'}</Link>
        </article>
      ))}
    </div>
  );
}
