import { Link } from 'react-router-dom';
import Math from '../../components/ResearchMath';
import { herdRoutes } from '../../data/projects';
import '../../styles/projects.css';

const sections = [
  ['framework', 'Research problem'],
  ['delayed-feedback', 'Delayed feedback'],
  ['numerical-investigations', 'Numerical investigation'],
  ['behavioural-modelling', 'Behavioural investigation'],
  ['discussion', 'Discussion']
] as const;

const references = [
  { authors: 'Fioravanti et al.', year: '2019', title: 'On the Ergodic Control of Ensembles', journal: 'Automatica' },
  { authors: 'Woodburn et al.', year: '2024', title: 'Herd Routes: A Feedback Control-Based Preventative System for Improving Female Pedestrian Safety on City Streets', journal: 'International Journal of Control' }
];

// Values transcribed from the owner's revision brief, not independently
// checked against the unavailable paper. Positive-class coding is unresolved:
// do not label precision/sensitivity as acceptance-class metrics.
const behaviouralResults = [
  ['Classification accuracy', '64%', '80.8%'],
  ['Area under the ROC curve', '0.70', null],
  ['Matthews correlation coefficient', '0.29', '0.51'],
  ['Reported positive-class precision', null, '39.3%'],
  ['Reported positive-class sensitivity', null, '86.8%']
] as const;

function FeedbackSchematic() {
  return (
    <figure className="research-figure">
      <div className="research-figure-scroll" tabIndex={0} role="region" aria-label="Feedback schematic; scroll horizontally on narrow screens">
        <svg className="research-schematic" viewBox="0 0 720 265" role="img" aria-labelledby="feedback-title feedback-description">
          <title id="feedback-title">Herd Routes feedback architecture</title>
          <desc id="feedback-description">The reference is compared with filtered aggregate participation. A controller sends an incentive to stochastic agents. Their outputs are summed and passed through an observation filter back to the comparison.</desc>
          <defs><marker id="feedback-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor" /></marker></defs>
          <g className="schematic-lines">
            <path d="M 5 100 H 44" markerEnd="url(#feedback-arrow)" />
            <path d="M 76 100 H 110" markerEnd="url(#feedback-arrow)" />
            <path d="M 260 100 H 380" markerEnd="url(#feedback-arrow)" />
            <path d="M 560 100 H 700" markerEnd="url(#feedback-arrow)" />
            <path d="M 650 100 V 205 H 560" markerEnd="url(#feedback-arrow)" />
            <path d="M 390 205 H 60 V 116" markerEnd="url(#feedback-arrow)" />
            <circle cx="60" cy="100" r="16" />
            <rect x="110" y="70" width="150" height="60" />
            <rect x="380" y="70" width="180" height="60" />
            <rect x="390" y="175" width="170" height="60" />
          </g>
          <g className="schematic-labels" textAnchor="middle">
            <text x="22" y="78">r(t)</text><text x="60" y="106">+</text>
            <text x="44" y="143">−</text><text x="92" y="78">e(t)</text>
            <text x="185" y="106">Controller</text>
            <text x="320" y="78">Incentive π(t)</text>
            <text x="470" y="96">Stochastic agents</text>
            <text x="470" y="117">and aggregation</text>
            <text x="627" y="78">y(t)</text>
            <text x="475" y="211">Observation filter</text>
            <text x="220" y="231">Filtered participation</text>
          </g>
        </svg>
      </div>
      <figcaption>Feedback from aggregate participation adjusts the incentive offered to individual agents. Original schematic drawn for this page from the documented architecture of Woodburn et al. (2024); not a reproduction of the paper’s figure.</figcaption>
    </figure>
  );
}

export default function HerdRoutesPage() {
  return (
    <article className="research-page">
      <Link className="text-link" to="/projects">All projects</Link>
      <div className="research-header">
        <p className="project-meta">Research · {herdRoutes.year} · {herdRoutes.institution}</p>
        <h1>{herdRoutes.title}</h1>
        <p className="project-meta">Authors: {herdRoutes.authors}</p>
        <p className="project-recognition">Recognition: {herdRoutes.recognition}</p>
      </div>

      <p className="research-abstract">Herd Routes proposes using monetary incentives and ensemble feedback control to encourage pedestrians to share walking routes. Our joint research investigated two barriers to this framework’s implementation: delayed participation measurements and uncertain behavioural responses to incentives. We formulated fixed-delay dynamics in continuous time, examined their sampled, history-augmented representation, and investigated linear stability alongside numerical behaviour under a delayed lag controller. A complementary empirical investigation used an online stated-preference survey of 1,291 participants and a revealed-preference field test of 291 participants to model detour acceptance through logistic regression. Together, these investigations connect the dynamics of population-level feedback with the calibration of individual response models, while distinguishing linear stability conditions, numerical evidence, and the external validity of behavioural predictions.</p>

      <nav className="research-contents" aria-label="Research sections">
        <span className="research-contents-label">On this page</span>
        <ul>{sections.map(([id, title]) => <li key={id}><a href={`#${id}`}>{title}</a></li>)}</ul>
      </nav>

      <section className="research-section" id="framework" aria-labelledby="framework-title">
        <h2 id="framework-title">Research problem and original framework</h2>
        <p>Woodburn et al. (2024) proposed Herd Routes to encourage shared walking routes in support of pedestrian safety. Building on Fioravanti et al. (2019), the framework regulates an ensemble of stochastic agents through a common incentive, rather than prescribing individual decisions.</p>
        <p>For <Math>{'N'}</Math> agents, each contribution <Math>{'y_i(t)'}</Math> enters the aggregate measured participation:</p>
        <Math block>{String.raw`y(t)=\sum_{i=1}^{N}y_i(t).`}</Math>
        <p>An observation filter processes this output; a controller adjusts the incentive <Math>{String.raw`\pi(t)`}</Math> relative to a desired participation reference <Math>{'r(t)'}</Math>.</p>
        <FeedbackSchematic />
        <p>Our 2025 project, <em>Further investigation of a viable Herd Routes system for pedestrian safety</em>, extended this framework around two questions:</p>
        <ol>
          <li>How do fixed feedback delays affect the dynamics and stability of the ensemble?</li>
          <li>How accurately can empirically calibrated probabilistic models represent pedestrian detour acceptance?</li>
        </ol>
      </section>

      <section className="research-section" id="delayed-feedback" aria-labelledby="delayed-title">
        <h2 id="delayed-title">Delayed feedback: mathematical formulation</h2>
        <h3>Continuous-time ensemble and delayed measurement</h3>
        <p>To introduce communication delay, we work with a continuous-time state collecting the aggregate plant, controller, and observation-filter dynamics. A fixed delay <Math>{String.raw`\tau`}</Math> makes the available participation measurement depend on the earlier output:</p>
        <Math block>{String.raw`\hat y(t)=y(t-\tau).`}</Math>
        <p>With the combined state denoted <Math>{String.raw`x_{\mathrm{aug}}`}</Math>, the delayed feedback enters a stochastic delay-differential equation:</p>
        <Math block>{String.raw`\begin{aligned}
          \dot{x}_{\mathrm{aug}}(t) ={}& A_{\mathrm{aug}}x_{\mathrm{aug}}(t)+B_{\mathrm{aug}}r(t)\\
          &+H_{\mathrm{aug}}x_{\mathrm{aug}}(t-\tau)\\
          &+w_0(t)+w_\tau(t-\tau).
        \end{aligned}`}</Math>
        <p><Math>{String.raw`A_{\mathrm{aug}}`}</Math> governs present-state dynamics, <Math>{String.raw`H_{\mathrm{aug}}`}</Math> couples the delayed state into the system, and <Math>{String.raw`B_{\mathrm{aug}}`}</Math> maps the reference input. The terms <Math>{String.raw`w_0`}</Math> and <Math>{String.raw`w_\tau`}</Math> collect current and delayed stochastic forcing. An initial history on <Math>{String.raw`[-\tau,0]`}</Math> supplies the states needed to evolve the DDE.</p>

        <h3>Zero-order-hold discretisation</h3>
        <p>Sampling at interval <Math>{'h'}</Math> separates the delay into complete sampling intervals and a fractional remainder:</p>
        <Math block>{String.raw`\tau=mh+\delta,\qquad m\in\mathbb{Z}_{\geq0},\quad 0\leq\delta<h.`}</Math>
        <p>In the sampled representation, write the combined state as <Math>{'x_a(k)'}</Math>. Under the zero-order-hold representation, the deterministic delayed-state relation is:</p>
        <Math block>{String.raw`\begin{aligned}
          x_a(k+1) ={}& \Phi x_a(k)+\Gamma r(k)\\
          &+H_0x_a(k-m)+H_1x_a(k-m-1).
        \end{aligned}`}</Math>
        <p><Math>{String.raw`\Phi`}</Math> propagates the present state and <Math>{String.raw`\Gamma`}</Math> maps the held reference over one sampling interval. The matrices <Math>{'H_0'}</Math> and <Math>{'H_1'}</Math> weight the history samples on either side of the delayed sampling location. A fractional delay therefore couples adjacent samples rather than reducing to a single integer shift.</p>

        <h3>History augmentation</h3>
        <p>Stacking the current state with its required history converts the delayed recurrence into a first-order system. For the recurrence above, one consistent ordering is:</p>
        <Math block>{String.raw`\begin{aligned}
          z_j(k)&=x_a(k-j),\quad j=0,\ldots,m+1,\\
          z(k)&=\operatorname{col}(z_0(k),\ldots,z_{m+1}(k)).
        \end{aligned}`}</Math>
        <p>If each sampled state has dimension <Math>{'n'}</Math>, the history state has dimension <Math>{'n(m+2)'}</Math>. Its transition is defined without ambiguous block positions by:</p>
        <Math block>{String.raw`\begin{aligned}
          (A_\tau z)_0&=\Phi z_0+H_0z_m+H_1z_{m+1},\\
          (A_\tau z)_j&=z_{j-1},\quad j=1,\ldots,m+1,\\
          B_\tau&=\operatorname{col}(\Gamma,0,\ldots,0).
        \end{aligned}`}</Math>
        <p>The first block advances the dynamics; the remaining blocks shift the retained history. When <Math>{'m=0'}</Math>, <Math>{String.raw`\Phi`}</Math> and <Math>{'H_0'}</Math> both act on the current coordinate. This yields:</p>
        <Math block>{String.raw`z(k+1)=A_\tau z(k)+B_\tau r(k).`}</Math>
        <p>The history coordinates make delay explicit in the transition matrix. Its spectrum can then be analysed using finite-dimensional linear-system tools.</p>

        <h3>Stability and the stochastic ensemble</h3>
        <p>For the homogeneous discrete linear model, asymptotic stability is equivalent to Schur stability:</p>
        <Math block>{String.raw`\rho(A_\tau)<1,\qquad \rho(A_\tau)=\max_{\lambda\in\sigma(A_\tau)}|\lambda|.`}</Math>
        <p>The research also examines the non-delayed transition matrix <Math>{String.raw`\Phi`}</Math>. Its stability does not ensure stability of <Math>{String.raw`A_\tau`}</Math>: delayed coupling changes both the state dimension and the eigenvalue problem.</p>
        <p>This criterion addresses decay of the homogeneous linear state. A stochastic forcing term need not produce a bounded sample path; moment bounds require suitable assumptions on that forcing. Convergence in distribution and existence or uniqueness of an invariant measure are further properties of the stochastic system. Ergodicity of the full ensemble requires the hypotheses of the ensemble-control theory, beyond the matrix inequality alone.</p>
      </section>

      <section className="research-section" id="numerical-investigations" aria-labelledby="numerical-title">
        <h2 id="numerical-title">Numerical investigation</h2>
        <h3>Delayed lag-controller experiment</h3>
        <p>The numerical investigation considers heterogeneous agents with logistic acceptance probabilities and a fixed feedback delay. A discrete lag controller adjusts the incentive using the present and previous regulation errors:</p>
        <Math block>{String.raw`\begin{aligned}
          \pi(k+1)={}&\pi^\star+\beta[\pi(k)-\pi^\star]\\
          &+\kappa[e(k)-\alpha e(k-1)].
        \end{aligned}`}</Math>
        <p>The controller parameters are <Math>{String.raw`(\alpha,\beta,\kappa)=(0.9,0.9,0.06)`}</Math>. Here <Math>{String.raw`\pi^\star`}</Math> is the baseline incentive and <Math>{'e(k)'}</Math> is the regulation error formed using delayed participation feedback.</p>
        <h3>Regulation and distributional behaviour</h3>
        <p>The experiments examine aggregate output relative to the reference, regulation error, and the corresponding incentive trajectory. Runs from different initial conditions investigate transient convergence; steady-state incentive distributions and variance investigations address the remaining stochastic variation.</p>
        <p>These quantities distinguish regulation of population participation from convergence of the controller’s probability law. Numerical agreement across initial conditions is evidence for the tested configuration, rather than a proof of a unique invariant distribution.</p>
        {/* Original numerical figures are not available. Required assets and
            parameter/source checks are listed in docs/herd-routes-review.md. */}
      </section>

      <section className="research-section" id="behavioural-modelling" aria-labelledby="behavioural-title">
        <h2 id="behavioural-title">Empirical behavioural investigation</h2>
        <p>The second investigation estimates the response functions on which ensemble feedback depends: the probability that a pedestrian accepts a walking detour for a given incentive and context.</p>
        <h3>Two experimental settings</h3>
        <dl className="research-study-design">
          <dt>Stated-preference survey · 1,291 valid participants</dt>
          <dd>Hypothetical walking-route choices varied monetary incentives, route distance, and environmental conditions.</dd>
          <dt>Revealed-preference field test · 291 valid participants</dt>
          <dd>At Monash University’s Clayton campus, participants faced an approximately 250-metre detour with monetary incentives ranging from $0.10 to $5.</dd>
        </dl>
        <p>The survey measures stated choices under described conditions; the field test measures observed choices in a particular environment. They provide distinct calibration settings, rather than interchangeable measures of behaviour.</p>
        <h3>Logistic regression</h3>
        <p>Writing detour-acceptance probability as <Math>{'p'}</Math>, an incentive-response model uses the log-odds link:</p>
        <Math block>{String.raw`\begin{aligned}
          \operatorname{logit}(p)&=\log\!\left(\frac{p}{1-p}\right)\\
          &=\theta_0+\theta_1\cdot\mathrm{TokenPerKm}.
        \end{aligned}`}</Math>
        <p><Math>{String.raw`\theta_0`}</Math> is the baseline log-odds; <Math>{String.raw`\theta_1`}</Math> measures log-odds sensitivity to incentive per kilometre. The formulation connects an experimentally measured choice probability with the probabilistic agent-response model used in feedback analysis.</p>
        <h3>Reported predictive performance</h3>
        <div className="research-table-scroll" tabIndex={0} role="region" aria-label="Behavioural model performance; scroll horizontally on narrow screens">
          <table className="research-results">
            <caption>Approximate reported model metrics by dataset. A dash indicates a value not reported in this summary.</caption>
            <thead><tr><th scope="col">Metric</th><th scope="col">Stated preference</th><th scope="col">Revealed preference</th></tr></thead>
            <tbody>{behaviouralResults.map(([metric, stated, revealed]) => (
              <tr key={metric}><th scope="row">{metric}</th><td>{stated ?? '—'}</td><td>{revealed ?? '—'}</td></tr>
            ))}</tbody>
          </table>
        </div>
        <p>Precision and sensitivity refer to the model’s reported positive class; neither is an overall detour-acceptance probability. In the field model, 80.8% accuracy coexists with 39.3% positive-class precision, illustrating why accuracy alone is an incomplete description of performance. Sensitivity measures the fraction of actual positives identified; precision measures the fraction of positive predictions that are correct.</p>
        <p>Class imbalance affects that interpretation. Matthews correlation coefficient summarises the association between predicted and observed classes using all four confusion-matrix counts; the stated-preference AUC describes discrimination across classification thresholds.</p>
        <h3>Interpretation and limitations</h3>
        <p>Survey sampling and limited geographic and demographic diversity constrain external validity. Hypothetical decisions can differ from field behaviour, and calibration at one campus does not ensure transfer to other environments. The fitted associations inform response modelling without establishing a universal causal effect of incentives.</p>
        {/* Probability-response curves require verified coefficients, outcome
            coding, and figure-use permission before inclusion. */}
      </section>

      <section className="research-section" id="discussion" aria-labelledby="discussion-title">
        <h2 id="discussion-title">Discussion and further research</h2>
        <p>The mathematical investigation studies how delayed information changes ensemble dynamics; the behavioural investigation examines how well probabilistic response models describe pedestrian decisions. Together, they address the connection between a feedback architecture and the population it is intended to regulate.</p>
        <p>Proposed extensions include stochastic or distributed communication delays; nonlinear, adaptive, and model predictive controllers; and more comprehensive empirical calibration across populations and environments. These directions extend the investigation rather than describe completed results.</p>
        <p>The project develops a delayed-state formulation and an empirical basis for studying collective dynamical systems under uncertainty. Its scope is mathematical modelling, stability analysis, numerical investigation, and behavioural prediction; real-world safety outcomes require separate evaluation.</p>
      </section>

      <section className="research-references" aria-labelledby="references-title">
        <h2 id="references-title">References</h2>
        <ul>{references.map((reference) => <li key={reference.title}>{reference.authors} ({reference.year}). <em>{reference.title}</em>. {reference.journal}.</li>)}</ul>
      </section>
    </article>
  );
}
