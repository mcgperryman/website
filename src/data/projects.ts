export type ProjectItem = {
  title: string;
  description: string;
  year: string;
  status?: string;
  tags: string[];
  href: string;
  githubHref?: string;
  previewImage?: string;
  published?: boolean;
  featured?: boolean;
  institution?: string;
  authors?: string;
  recognition?: string;
};

export const herdRoutes: ProjectItem = {
  title: 'Advancing the Herd Routes System Through Explorations in Ergodic Control Theory',
  description: 'An investigation into the mathematical stability and behavioural assumptions underlying Herd Routes, a feedback-control framework for improving pedestrian safety. We extended the original formulation to incorporate delayed feedback, investigated stability and convergence through numerical simulations, and developed empirical models of pedestrian willingness to accept incentivised detours.',
  year: '2025',
  status: 'Research',
  institution: 'Monash University',
  authors: 'Matthew Perryman and Georgia Katsaros',
  recognition: 'Best Final Year Project Paper 2025',
  tags: ['Ergodic Control', 'Delay Differential Equations', 'Stochastic Systems', 'Logistic Regression'],
  href: '/projects/herd-routes',
  published: true,
  featured: true
};

const projects: ProjectItem[] = [
  herdRoutes,
  {
    title: 'MPC from Scratch',
    description: 'A self-contained controller built with plain numerical routines and domain-specific constraints.',
    year: '2025',
    status: 'Notebook',
    tags: ['MPC', 'Python', 'Simulation'],
    href: '/projects/mpc-from-scratch',
    published: false,
    featured: false
  },
  {
    title: 'DMC Step Response Controller',
    description: 'A deployment-focused discrete-time controller tuned to plant step responses and disturbance rejection.',
    year: '2024',
    status: 'Technical note',
    tags: ['DMC', 'Classical Control', 'Tuning'],
    href: '/projects/dmc-step-response-controller',
    published: false,
    featured: false
  },
  {
    title: 'Spectral Estimation Notebook',
    description: 'A reproducible notebook exploring spectral estimation, noise filtering, and system identification.',
    year: '2024',
    status: 'Notebook',
    tags: ['Signal Processing', 'Spectral Analysis', 'Notebook'],
    href: '/projects/spectral-estimation-notebook',
    published: false,
    featured: false
  }
];

export default projects;
