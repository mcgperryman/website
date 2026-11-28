import Section from '../components/Section';
import Photograph from '../components/Photograph';

export default function AboutPage() {
  return (
    <>
      <Section title="About">
        <div className="about-intro">
          <div style={{ color: '#555555' }}>
            <p>
              I am an electrical engineer from Australia with a background in control systems, econometrics and applied mathematics. I am particularly interested in how mathematical models can help us understand, predict and optimise the behaviour of complex systems under uncertainty.
            </p>
            
            <h1 style={{ color: '#30343B', fontSize: '26px' }}> Background </h1>
            <p>
              I graduated from Monash University in 2025 with a Bachelor of Engineering (Honours) and Commerce, specialising in Electrical and Computer Systems Engineering and the Mathematical Foundations of Econometrics.
            </p>

            <p>
              I currently work in Advanced Process Control at Viva Energy's Geelong Refinery. Here I work with industrial control systems, model predictive control, real-time optimisation and process data. 
              This work has given me an appreciation for the challenges involved in translating mathematical theory into practical decision-making.
            </p>
            
            <h1 style={{ color: '#30343B', fontSize: '26px' }}> Research & Interests </h1>

            <p>
              My final year project explored the Herd Routes System, a framework for understanding pedestrian route formation based on ergodic control theory. The project involved reformulating the underlying mathematical model into a delay differential equation,
              and proving the invariance propeties of the system under continuous and discretised dynamics. This paper received the Best Final Year Project Paper award in 2025.
            </p>

            <p>
              My broader interests include stochastic and optimal control, statistical inference, numerical optimisation and dynamical systems. 
              I'm particularly interested in how these fields intersect in problems involving uncertainty, feedback, and decision-making.
              Through this website, I document research, mathematical explorations, and engineering projects that connect theory with practical applications.
            </p> 

            <h1 style={{ color: '#30343B', fontSize: '26px' }}> Outside Work </h1>
            <p>
              In my free time, I enjoy surfing, skiing, and all sorts of outdoor activities. 
            </p>
          </div>

          <Photograph
            src="/images/profile/me_snow.jpg"
            initials="MM"
            caption="Me skiing at Mt Hotham, Australia."
          />
        </div>
      </Section>
    </>
  );
}
