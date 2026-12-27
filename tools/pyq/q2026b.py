# TNPSC CTSE (Non-Interview Posts) 2026 Paper II, EEE & ECE (Code 514), 07.09.2026 AN. P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")



S = CS
P("According to Kalman's test for observability, a linear time-invariant system with an n × n state matrix A and an output matrix C is completely observable if and only if the observability matrix V = [C; CA; … ; CA^{n−1}] satisfies which of the following conditions?",
  ["determinant of V is equal to n", "rank of V is equal to n", "trace of V is equal to n", "null of V is equal to n"], 1,
  "Kalman: observable ⇔ ==rank [C; CA; … ; CA^{n−1}] = n==. Controllable ⇔ rank [B AB … A^{n−1}B] = n.", sec=S)
P("Match the state-to-output behaviour with its observability property:\n(a) every state variable affects some or all of the system outputs over time\n(b) at least one state variable is completely decoupled and never affects the output\n(c) the output matrix is defined as a fixed identity matrix\n1. unobservable system  2. completely observable system  3. trivial observation",
  ["(a)1 (b)2 (c)3", "(a)2 (b)1 (c)3", "(a)3 (b)1 (c)2", "(a)2 (b)3 (c)1"], 1,
  "(a) every state shows up in y → completely observable (2); (b) a hidden state → unobservable (1); (c) C = I means every state is measured directly → trivial observation (3). ==2-1-3==.", sec=S)
P("When transforming an LTI system (A, B, C) into its Observable Canonical Form (OCF), identify the correct sequence of steps to find the final matrices.\n1. Construct the upper-triangular Toeplitz matrix W using the polynomial coefficients.\n2. Determine the characteristic equation coefficients from det(sI − A) = 0.\n3. Compute the OCF matrices A_{0} = P^{−1}AP, B_{0} = P^{−1}B and C_{0} = CP.\n4. Evaluate the similarity transformation matrix P = (WQ_{0})^{−1}.\n5. Build the observability matrix Q_{0} from the pair (A, C).",
  ["2 → 5 → 1 → 4 → 3", "5 → 2 → 4 → 1 → 3", "2 → 1 → 5 → 3 → 4", "5 → 1 → 2 → 4 → 3"], 0,
  "Coefficients a_{i} (2) → observability matrix Q_{0} (5) → W from the a_{i} (1) → P = (WQ_{0})^{−1} (4) → transformed matrices (3): ==2-5-1-4-3==.", sec=S)
P("Let A be an n × n square matrix and λ a scalar. Choose the true statement regarding the eigenvalues of A.",
  ["eigenvalues are the roots of the characteristic equation |A − λI| = 0", "eigenvalues are the non-zero solutions of the linear system AX = 0", "eigenvalues are always equal to the diagonal elements of A", "eigenvalues are the vectors that satisfy Ax = λx"], 0,
  "==|A − λI| = 0== gives the eigenvalues. Diagonal elements are eigenvalues only for a triangular/diagonal matrix; x in Ax = λx is the eigenVECTOR.\n• Sum of eigenvalues = trace; product = determinant.", sec=S)
P("In a root locus plot, the point at which the asymptotes cross the real axis is known as the",
  ["centroid", "angle of arrival", "angle of departure", "break-away point"], 0,
  "==Centroid== σ = (Σpoles − Σzeros)/(P − Z); asymptote angles = (2q + 1)180°/(P − Z).", sec=S)
P("Arrange the following root locus construction steps in the correct order.\n1. Determine the root locus on the real axis.\n2. Find the breakaway and break-in points.\n3. Locate the poles and zeros on the s-plane.\n4. Determine the asymptotes and their meeting point with the real axis.\n5. Find the points where the root locus may cross the imaginary axis.",
  ["5, 4, 3, 2, 1", "3, 1, 4, 2, 5", "2, 3, 1, 4, 5", "1, 2, 4, 5, 3"], 1,
  "Poles/zeros (3) → real-axis segments (1) → asymptotes & centroid (4) → break points (2) → jω crossing by Routh (5): ==3, 1, 4, 2, 5==, then angles of departure/arrival.", sec=S)
P("Which of the following statements are true about the Bode plot?\n(i) Gain crossover, phase crossover, gain margin and phase margin are more easily determined on the Bode plot than from the Nyquist plot.\n(ii) In the absence of a computer, a Bode diagram can be sketched by approximating the magnitude and phase with straight-line segments.\n(iii) Absolute and relative stability of only non-minimum phase systems can be determined from the Bode plot.",
  ["(i) only", "(ii) only", "(i) and (ii) only", "(i) and (iii) only"], 2,
  "(i), (ii) true. (iii) is false — the Bode plot directly gives stability for ==minimum-phase== systems. Answer ==(i) and (ii)==.", sec=S)
P("Determine the range of A for stability of a unity feedback system whose open loop transfer function is G(s) = A/[s(s + 1)(s + 2)].",
  ["0 < A < 12", "0 < A < 9", "0 < A < 6", "0 < A < 18"], 2,
  "q(s) = s^{3} + 3s^{2} + 2s + A. Routh: 3 × 2 > A → ==0 < A < 6== (at A = 6, oscillation at ω = √2).", sec=S)
P("Make a Routh array and identify how many roots of the polynomial P(s) = 3s^{7} + 9s^{6} + 6s^{5} + 4s^{4} + 7s^{3} + 8s^{2} + 2s + 6 lie in the right half of the s-plane.",
  ["three roots", "seven roots", "four roots", "five roots"], 2,
  "Routh first column: 3, 9, 4.67, −13.29, 10.03, 15.0, −9.82, 6 → ==4 sign changes → 4 roots== in the RHP (two complex pairs; confirmed by solving the polynomial).", sec=S)
P("A unity negative feedback system has an open loop transfer function G(s) = K/[s(s + 10)]. The gain K for the system to have a damping ratio of 0.25 is",
  ["4", "20", "400", "100"], 2,
  "s^{2} + 10s + K: 2ζω_{n} = 10 → ω_{n} = 10/(2 × 0.25) = 20 → K = ω_{n}^{2} = ==400==.", sec=S)
P("The time domain response of a second order control system for a unit step input is shown. Identify the type of damping present in the response.",
  ["over damping", "critical damping", "no damping", "under damping"], 3,
  "Oscillations that die out around the final value 1 → ==under damped (0 < ζ < 1)==. ζ = 0 would give constant oscillations; ζ ≥ 1 gives no overshoot.", fig=(8, 255, 458, 640, 625), sec=S)
P("Determine the type and order of the system whose transfer function is G(s)H(s) = 20(s + 2)/[s^{2}(s + 3)(s + 0.5)].",
  ["type-1, order-3", "type-1, order-2", "type-3, order-4", "type-2, order-4"], 3,
  "Poles at the origin = 2 → ==type 2==; highest power of s in the denominator = 4 → ==order 4==.", sec=S)
P("The approximate polar plot of the RC filter network shown (series R, output across C) is the one given in option",
  ["plot (A)", "plot (B)", "plot (C)", "plot (D)"], 2,
  "G(jω) = 1/(1 + jωRC): starts at 1∠0°, ends at 0∠−90° → a ==semicircle in the fourth quadrant from 1 to the origin== — plot (C).", fig=(9, 142, 195, 730, 810), sec=S)
P("Which of the following statements are true about stability of control systems?\n(i) Absolute stability indicates whether the system is stable or not.\n(ii) Relative stability indicates how stable the system is.\n(iii) Absolute stability cannot be checked by the Routh-Hurwitz criterion.\n(iv) Time domain analysis uses gain margin to find relative stability.",
  ["(i) only", "(i) and (ii) only", "(iii) only", "(i), (ii) and (iv) only"], 1,
  "(iii) false — Routh checks absolute stability. (iv) false — gain margin is a FREQUENCY-domain measure. ==(i) and (ii)==.", sec=S)
P("Assertion [A]: Introducing negative feedback into a control system reduces the overall system gain while enhancing its absolute stability.\nReason [R]: The closed-loop transfer function denominator for a negative feedback system is (1 + G(s)H(s)), which scales down the forward path gain by a factor of (1 + G(s)H(s)).",
  ["both [A] and [R] are true and [R] is the correct explanation of [A]", "both [A] and [R] are true, but [R] is not the correct explanation of [A]", "[A] is true, but [R] is false", "[A] is false, but [R] is true"], 0,
  "As per the key ==(A)==: T = G/(1 + GH), so gain falls by (1 + GH).\n• Remember: feedback reduces gain and sensitivity, increases bandwidth — but too much loop gain can make a system unstable.", sec=S)
P("A signal flow graph has an input y and an output x, with three parallel paths from y to x: d^{2}/dx^{2}; d/dx followed by 2/3; and 11/2. Which differential equation correctly represents this system?",
  ["d^{2}y/dx^{2} + (2/3)dy/dx − (11/2)y = 0", "y d^{2}y/dx^{2} − (2/3)dy/dx − (11/2)y = 0", "y d^{2}y/dx^{2} − (2/3)dy/dx − (11/2)y = x", "d^{2}y/dx^{2} + (2/3)dy/dx + (11/2)y = x"], 3,
  "Parallel paths add: x = (d^{2}/dx^{2})y + (2/3)(d/dx)y + (11/2)y → ==d^{2}y/dx^{2} + (2/3)dy/dx + (11/2)y = x==.", fig=(11, 190, 230, 700, 410), sec=S)
P("In signal flow graph analysis, identify the condition required to classify two or more loops as non-touching.",
  ["they share at least one common branch", "they do not share any common nodes", "they share the same input and output nodes", "they travel in opposite directions"], 1,
  "Non-touching loops have ==no common node==. Mason: Δ = 1 − ΣL_{1} + ΣL_{1}L_{2}(non-touching pairs) − …", sec=S)
P("Identify the components of a feedback control system: (a) open loop system (plant) (b) feedback path elements (c) error detector (d) controller",
  ["(a), (b), (c) and (d)", "(a) and (b) only", "(a) and (c) only", "(a), (b) and (c) only"], 0,
  "A closed loop has ==all four==: plant, feedback element (sensor), error detector (comparator) and controller.", sec=S)
P("Find the closed loop transfer function of the given second order feedback control system (unity negative feedback, forward path k/[s(s + a)]).",
  ["T(s) = k/(s^{2} + as + k)", "T(s) = k/(s^{2} + a)", "T(s) = k/(s^{2} + k)", "T(s) = k/(s^{2} + a + k)"], 0,
  "T = G/(1 + G) = ==k/(s^{2} + as + k)== → ω_{n} = √k, ζ = a/(2√k).", fig=(12, 240, 508, 625, 640), sec=S)
P("Find the transfer function represented by dc(t)/dt + 2c(t) = r(t).",
  ["G(s) = 1/(s − 1)", "G(s) = 1/(s − 2)", "G(s) = 1/(s + 1)", "G(s) = 1/(s + 2)"], 3,
  "Laplace (zero initial conditions): (s + 2)C(s) = R(s) → ==1/(s + 2)== (τ = 0.5 s).", sec=S)

S = DP
P("In a wired network, the time interval in which frames can overlap (collide) is called the",
  ["contention period", "continuous time", "channel throughput", "channel load"], 0,
  "==Contention period== (vulnerable time) — the window in which two stations' frames can collide. Pure ALOHA: 2T_{fr}; slotted ALOHA: T_{fr}.", sec=S)
P("The data link layer divides the stream of bits received from the network layer into data units called",
  ["segments", "frames", "datagrams", "messages"], 1,
  "Data units: transport → segments, network → packets/datagrams, ==data link → frames==, physical → bits.", sec=S)
P("When data are transmitted from device A to device B, the header from A's layer 5 is read by B's ______ layer.",
  ["physical", "session", "transport", "presentation"], 1,
  "Peer-to-peer: each header is read by the SAME layer at the receiver. Layer 5 = ==session==. (OSI: 1 physical, 2 data link, 3 network, 4 transport, 5 session, 6 presentation, 7 application.)", sec=S)
P("TDM can manage sources of various",
  ["frequency division", "bandwidth", "wavelength", "data rates"], 3,
  "TDM handles sources of ==different data rates== by multilevel multiplexing, multiple-slot allocation or pulse stuffing.", sec=S)
P("Good performance of the envelope detector is attained under the condition (R_{c} = RC time constant, f_{c} = carrier, W = message bandwidth)",
  ["1/f_{c} << R_{c} << 1/W", "1/f_{c} >> R_{c} >> 1/W", "f_{c} << R_{c} << 1/(2W)", "1/f_{c} << R_{c} and R_{c} >> 1/W"], 0,
  "==1/f_{c} << RC << 1/W==: slow enough to hold the peaks between carrier cycles, fast enough to follow the envelope (else diagonal clipping).", sec=S)
P("For Chebyshev Type-I filters, as the ripple factor ε → 0, the filter approaches a",
  ["low pass filter", "Chebyshev Type-II filter", "high pass filter", "Butterworth filter"], 3,
  "|H|^{2} = 1/(1 + ε^{2}C_{N}^{2}(Ω)); with ε → 0 the passband becomes flat → ==Butterworth==-like (maximally flat) response.", sec=S)
P("Which of the following is an advantage of the bilinear transformation over impulse invariance?",
  ["easier computation", "no frequency warping", "preserves magnitude response exactly", "prevents aliasing"], 3,
  "The BLT maps the whole jΩ axis once onto the unit circle → ==no aliasing== (but it has frequency WARPING: Ω = (2/T)tan(ω/2), so pre-warp). Impulse invariance aliases, so it suits only LPF/BPF.", sec=S)
P("The second order system function of the normalized Butterworth filter is",
  ["1/(s^{2} + √2 s + 1)", "1/(s^{2} + 2s + 1)", "1/(s + 1)", "1/(s^{2} + s + 1)"], 0,
  "N = 2: poles at angles 135°, 225° → ==s^{2} + √2s + 1== (ζ = 0.707). N = 3: (s + 1)(s^{2} + s + 1).", sec=S)
P("An FIR filter has length N = 23. Its group delay equals",
  ["12", "22", "11", "24"], 2,
  "Linear-phase FIR: τ = (N − 1)/2 = ==11 samples==.", sec=S)
P("For a real sequence x(n), X(2) = 3 + j4 for an 8-point DFT. Then X(6) equals",
  ["3 + j4", "−3 + j4", "−3 − j4", "3 − j4"], 3,
  "Real x(n): X(N − k) = X*(k) → X(6) = X*(2) = ==3 − j4==.", sec=S)
P("The speed improvement factor for complex multiplications in the FFT algorithm, if N = 256, is",
  ["113.8", "64", "31.87", "8.0"], 1,
  "DFT: N^{2} = 65536; FFT: (N/2)log_{2}N = 128 × 8 = 1024 → ==64==.", sec=S)
P("In ARM processors, the SWI instruction is used to",
  ["switch the processor to supervisor mode to execute OS code and handle exceptions", "switch the processor to user mode for normal program execution", "enter undefined mode for illegal instruction detection", "trigger fast interrupt handling for high speed external devices"], 0,
  "SWI (software interrupt, now SVC) → ==supervisor mode== — the way user programs call OS services. ARM modes: User, FIQ, IRQ, SVC, Abort, Undefined, System.", sec=S)
P("A stable analog LTI system H_{a}(s) has all its poles strictly in the left half of the s-plane. It is converted into a discrete time system H(z) using the impulse invariance method with sampling period T > 0. Which statement is true?",
  ["the resulting digital system is stable because the poles map inside the unit circle", "the resulting digital system is marginally stable regardless of pole locations", "the resulting digital system is unstable due to aliasing", "stability depends on the frequency warping introduced by the transformation"], 0,
  "Poles map as z = e^{s_{k}T}; Re(s_{k}) < 0 → |z| < 1 → ==stable==.", sec=S)
P("The program counter in a PIC microcontroller is used to",
  ["control ports", "store the ALU result", "point to the next instruction", "store data"], 2,
  "PC holds the address of the ==next instruction== to fetch (13-bit PC in PIC16, with PCL/PCLATH).", sec=S)
P("The PIC microcontroller falls under ______ architecture.",
  ["RISC", "MISC", "CISC", "SISC"], 0,
  "PIC = ==RISC== (≈35 instructions in PIC16) with a Harvard memory structure. 8051 = CISC.", sec=S)
P("A standard 8051 microcontroller provides 32 programmable I/O lines with each I/O port being the same width. The number of I/O ports available is",
  ["3 ports", "4 ports", "8 ports", "32 ports"], 1,
  "32/8 = ==4 ports== (P0–P3). P0 needs external pull-ups; P3 has alternate functions (RxD, TxD, INT0/1, T0/1, WR, RD).", sec=S)
P("The level triggering interrupts of the 8085 CPU are",
  ["RST 6.5 and RST 5.5", "RST 7.5 and RST 6.5", "RST 5.5 and RST 7.5", "INTR and TRAP"], 0,
  "==RST 6.5 and RST 5.5== (and INTR) are level-sensitive; RST 7.5 is rising-edge; TRAP is both edge and level.", sec=S)
P("The number of clock cycles required to execute the NOP operation in 8086 is",
  ["1", "2", "3", "4"], 2,
  "8086 NOP (XCHG AX, AX) = ==3 clock states==. (8085 NOP = 4 T-states.)", sec=S)
P("The 8086 microprocessor has",
  ["20 address lines and 16 data lines", "16 address lines and 20 data lines", "16 address lines and 16 data lines", "20 address lines and 20 data lines"], 0,
  "==20 address lines (1 MB) and 16 data lines==, multiplexed as AD0–AD15. 8085: 16 address, 8 data.", sec=S)
P("Which of the following is the vector address of the non-maskable and highest priority interrupt in 8085?",
  ["003CH", "0034H", "0024H", "002CH"], 2,
  "TRAP → ==0024H==. RST 7.5 → 003CH, RST 6.5 → 0034H, RST 5.5 → 002CH.", sec=S)

S = AD
P("A (binary weighted resistor) DAC has 6 bits and a reference voltage of 10 V. Calculate the minimum value of R such that the maximum output current does not exceed 10 mA (approximate value of R).",
  ["2 kΩ", "4 kΩ", "3 kΩ", "1 kΩ"], 0,
  "MSB resistor R, then 2R, 4R … 32R: I_{max} = (V_{R}/R)(1 + ½ + … + 1/32) = 1.969 V_{R}/R ≤ 10 mA → R ≥ 1.97 kΩ ≈ ==2 kΩ==.", sec=S)

S = DP
P("Low frequency signals (400 Hz – 70 kHz) cannot be directly transmitted by radio primarily because",
  ["they require impractically large antennas", "they are too noisy", "they cannot be multiplexed", "they violate the Nyquist theorem"], 0,
  "Antenna length ≈ λ/4; at 10 kHz λ = 30 km → ==impractically large antenna== — hence modulation onto a high-frequency carrier.", sec=S)

S = MI
P("A temperature controller has a proportional band of 5 % and a set-point of 500 °F. The proportional band in degrees Fahrenheit is",
  ["50 °F", "25 °F", "100 °F", "5 °F"], 1,
  "As per the key, taking the band on a 0–500 °F span: 5 % × 500 = ==25 °F==.\n• PB (%) = 100/K_{p}; a narrow band means high gain (near on–off action).", sec=S)
P("In a PLC rung, three Normally Open (NO) contacts are connected in series to control an output coil. If one contact fails in the closed state, the output will",
  ["always be OFF", "always be ON", "oscillate", "depend on the other inputs"], 3,
  "Series NO contacts = AND. A contact stuck closed is just a permanent 1, so the coil is ON only when ==the other two contacts close== — the output depends on the other inputs.", sec=S)

S = AD
P("For a 5-bit resistive divider (DAC), determine the output voltage for a digital input of 10111 (0 = 0 V, 1 = +10 V).",
  ["7.18 V", "7.42 V", "9.35 V", "8.42 V"], 1,
  "V_{o} = V × (decimal value)/(2^{n} − 1) = 10 × 23/31 = ==7.42 V==.", sec=S)

S = MI
P("Which recording method is most suitable for instrumentation tape recorders when handling very low frequencies down to DC?",
  ["direct recording", "frequency modulation recording", "pulse amplitude modulation recording", "high bias audio recording"], 1,
  "==FM recording== responds down to dc (the signal is in the carrier frequency, not the tape flux rate). Direct recording cannot go below ~50–100 Hz.", sec=S)
P("In an electromagnetic type flow meter:\nAssertion [A]: AC excitation of the electromagnet is done to produce an AC emf.\nReason [R]: AC emf can be easily amplified compared to DC.",
  ["both [A] and [R] are correct, and [R] is the correct explanation of [A]", "both [A] and [R] are correct, but [R] is not the correct explanation of [A]", "both [A] and [R] are not correct", "[A] is correct, [R] is not correct"], 0,
  "As per the key ==(A)==. e = Blv; ac excitation gives an ac emf that is easy to amplify.\n• The other big reason: ac excitation avoids polarisation/electrolysis at the electrodes, which a dc field would cause. The fluid must be conductive.", sec=S)
P("A resistance wire strain gauge uses a soft iron wire of small diameter. The gauge factor is +4.0. Neglecting the piezoresistive effects, calculate the Poisson's ratio.",
  ["3", "5", "1.5", "2.5"], 2,
  "G = 1 + 2ν (no piezoresistive term) → 4 = 1 + 2ν → ν = ==1.5==. (A textbook exercise — real metals have ν ≈ 0.3.)", sec=S)
P("In an industrial furnace, an operator notes that the metal inside a kiln has changed colour from dark red to a vibrant orange. What is the estimated change in temperature of the metal?",
  ["it has cooled to 400 °C from 800 °C", "it has cooled to 800 °C from 1200 °C", "it has heated up from 600 °C to 1200 °C", "it has heated up from 600 °C to 900 °C"], 3,
  "Glow colours: dull/dark red ≈ 600 °C, cherry red ≈ 750 °C, orange ≈ 900 °C, yellow ≈ 1100 °C, white ≈ 1300 °C → ==600 → 900 °C==. Optical pyrometers use this idea.", sec=S)
P("The switching time of an LED is of the order of",
  ["1 s – 10 s", "1 ms – 10 ms", "1 µs – 100 µs", "1 ns – 10 ns"], 3,
  "LEDs are fast: ==ns range==. LCDs are slow (ms).", sec=S)
P("Why is Maxwell's inductance-capacitance bridge restricted to coils with Q between 1 and 10?\n1. The bridge requires a high supply frequency to balance high Q coils, which burns out the circuit.\n2. Achieving balance requires a very high variable resistor.\n3. It requires a variable inductor rather than a capacitor, and variable inductors have poor Q.\n4. The balance equation becomes entirely frequency dependent when Q exceeds 10.",
  ["1", "2", "3", "4"], 1,
  "Q = ωC_{1}R_{1}: a high Q needs an ==impractically large R_{1}== (statement 2). For Q > 10 use Hay's bridge; for Q < 1 balance converges poorly.", sec=S)
P("The Wien bridge is widely used in electrical instrumentation. Which of the following identifies its application and characteristics?\n1. Measurement of ultra high inductance; balance equations independent of frequency.\n2. Measurement of dielectric loss in HV capacitors; balance needs a variable standard inductor.\n3. Measurement of audio frequencies; balance equations highly dependent on source frequency.\n4. Measurement of low resistance; balance eliminates lead and contact resistance errors.",
  ["1", "2", "3", "4"], 2,
  "Wien bridge: ==audio-frequency measurement, frequency-dependent balance== f = 1/(2π√(R_{1}R_{2}C_{1}C_{2})); also used in harmonic distortion analysers. (2 = Schering, 4 = Kelvin double bridge.)", sec=S)
P("What is the fundamental operating principle of a bolometer?",
  ["photoelectric effect where incident photons release free electrons", "piezoelectric effect where mechanical pressure generates voltage", "change in resistance due to heating by incident radiation", "thermoelectric voltage generated across two dissimilar junctions"], 2,
  "Bolometer (and barretter/thermistor RF power meters): ==radiation heats the element → its resistance changes==, measured in a bridge.", sec=S)
P("Which of the following bridges is used to measure the dielectric loss of a given component?",
  ["Hay's bridge", "Maxwell's inductance capacitance bridge", "Owen's bridge", "Schering bridge"], 3,
  "==Schering bridge== measures capacitance and the dissipation factor tan δ (dielectric loss), especially at high voltage.", sec=S)
P("In an oscilloscope, during the retrace time, the electrons forming the horizontal beam will",
  ["move from top to bottom of the screen", "move from left to right on the screen", "move from right to left on the screen", "move from bottom to top of the screen"], 2,
  "Sweep: left → right (trace); ==flyback/retrace: right → left==, blanked so it is not seen.", sec=S)
P("Find the value of the multiplier resistance on the 50 V range of a dc voltmeter that uses a 500 µA meter movement with an internal resistance of 1 kΩ.",
  ["99 kΩ", "100 kΩ", "1 kΩ", "101 kΩ"], 0,
  "R_{s} = V/I_{m} − R_{m} = 50/500 µA − 1 k = 100 k − 1 k = ==99 kΩ==. Sensitivity = 1/I_{m} = 2 kΩ/V.", sec=S)
# Q57 skipped: same question as 2018 Q25.
P("A permanent magnet moving coil instrument has a coil of 15 mm × 12 mm. The flux density in the air gap is 1.8 × 10^{−3} Wb/m^{2} and the spring constant is 0.14 × 10^{−6} N·m/rad. Determine the number of turns required to produce an angular deflection of 90° when a current of 5 mA flows through the coil.",
  ["55", "104", "136", "440"], 2,
  "NBAI = Kθ → N = (0.14 × 10^{−6} × π/2)/(1.8 × 10^{−3} × 180 × 10^{−6} × 5 × 10^{−3}) = 2.199 × 10^{−7}/1.62 × 10^{−9} ≈ ==136 turns==.", sec=S)
P("A circular piece of specimen has a surface resistance R_{s}. Its diameter is d and the thickness is t. The surface resistivity (ρ_{s}) of the specimen is given by",
  ["(πd^{2}R_{s})/t", "(πdR_{s})/t", "(R_{s}t)/(πd^{2})", "(R_{s}t)/(πd)"], 1,
  "As per the key, ==ρ_{s} = πdR_{s}/t==. Surface resistivity = R_{s} × (perimeter of the electrode)/(length of the current path); here the paper uses πd for the perimeter and t for the path.", sec=S)
# Q60 skipped: same question as 2024 Paper III Q137.
S = AD
P("In a (fusible-link) ROM, the programming is done by applying a ______ to each output terminal where a logic 1 must be stored.",
  ["current pulse", "voltage", "power pulse", "spike"], 0,
  "As per the key, a ==current pulse== blows (or keeps) the fuse link at that location. PROM is one-time; EPROM erased by UV; EEPROM electrically.", sec=S)
P("A digital unit that has several data input lines and a single output line is called a",
  ["multiplier", "multiplexer", "sequential circuit", "decoder"], 1,
  "==Multiplexer== (many-to-one, select lines choose the input). Demultiplexer: one-to-many.", sec=S)
P("The characteristic table shown (X = 0 → Q(t + 1) = Q(t), no change; X = 1 → Q(t + 1) = Q'(t), complement) is for a",
  ["RS flipflop", "JK flipflop", "D flipflop", "T flipflop"], 3,
  "==T flip-flop==: Q^{+} = T ⊕ Q. (JK with J = K = T.)", fig=(25, 285, 372, 565, 480), sec=S)
P("What does the state diagram shown represent? (state x → y on input 11 with output 0; y → x on input 00 with output 1)",
  ["parallel sequence detector", "serial sequence detector", "serial binary adder", "parallel binary adder"], 2,
  "Two states = carry 0 (x) and carry 1 (y). 1 + 1 with no carry gives sum 0, carry 1 (x → y); 0 + 0 with carry gives sum 1, carry 0 (y → x) → ==serial binary adder==.", fig=(25, 250, 640, 640, 818), sec=S)
P("The presence of diode D_{1} at the input of a TTL inverter is for",
  ["half wave rectification", "protection", "grounding V_{cc}", "decreasing output voltage"], 1,
  "The input clamp diode ==protects== the input from negative voltages and ringing.", sec=S)
P("What does the figure shown represent? (a p-MOS Q_{1} from V_{DD} and an n-MOS Q_{2} to ground with common gates and common drains)",
  ["CMOS inverter", "MOS attenuator", "CMOS attenuator", "CMOS transistor"], 0,
  "Complementary pair with joined gates (input) and drains (output) = ==CMOS inverter==; nearly zero static power.", fig=(26, 270, 410, 615, 612), sec=S)
P("The propagation delay of Diode-Transistor Logic is about",
  ["25 s", "25 ns", "20 ms", "18 s"], 1,
  "DTL ≈ ==25–30 ns==. TTL ≈ 10 ns, ECL ≈ 1–2 ns (fastest), CMOS ≈ tens of ns.", sec=S)
P("Complement the expression A'B + CD'.",
  ["A'B' + C'D'", "AB · CD", "(A + B') · (C' + D)", "(A' + B') · (C' + D)"], 2,
  "De Morgan: (A'B + CD')' = (A'B)'(CD')' = ==(A + B')(C' + D)==.", sec=S)
P("The signed fixed-point number in the floating point representation of a number is called the",
  ["access", "mantissa", "dividend", "binary"], 1,
  "Floating point = ==mantissa (signed fixed-point fraction)== × base^{exponent}. IEEE-754 single: 1 sign, 8 exponent (bias 127), 23 mantissa bits.", sec=S)
P("A string of four bits is called a",
  ["bits", "binits", "nibble", "byte"], 2,
  "4 bits = ==nibble==; 8 bits = byte; 16 bits = word (in 8086).", sec=S)
P("A circuit that can run in either of two modes, monostable or astable, is the",
  ["555 timer IC", "741 op amp IC", "RS flip flop IC", "monostable IC"], 0,
  "==555 timer==: monostable T = 1.1RC; astable f = 1.44/[(R_{A} + 2R_{B})C].", sec=S)
P("Indicate which of the following is/are true:\n(a) a Schmitt trigger is a wave shaping circuit\n(b) a Schmitt trigger can be used as a voltage comparator\n(c) the hysteresis in a Schmitt trigger is valuable in conditioning noisy signals for use in digital circuits",
  ["(a), (b), (c) true", "(a), (c) true, (b) false", "(b), (c) true, (a) false", "(a), (b) true, (c) false"], 0,
  "==All three are true==. A Schmitt trigger is a regenerative comparator with two thresholds (UTP/LTP); the hysteresis rejects noise and squares up slow edges.", sec=S)
P("Two voltages of +0.6 V and −1.4 V are applied to the two input resistors of a (inverting) summing amplifier with R_{1} = 400 kΩ, R_{2} = 100 kΩ and R_{f} = 100 kΩ. Determine the output voltage.",
  ["2.5 V", "1.25 V", "2.00 V", "1.4 V"], 1,
  "V_{o} = −[(100/400)(0.6) + (100/100)(−1.4)] = −(0.15 − 1.4) = ==+1.25 V==.", sec=S)
P("For a Clapp oscillator, the equivalent capacitance is given by",
  ["1/(C_{1} + C_{2} + C_{3})", "1/(1/C_{1} + 1/C_{2} + 1/C_{3})", "C_{1} + C_{2} + C_{3}", "C_{1}C_{2}/(C_{2} + C_{3})"], 1,
  "Clapp = Colpitts with C_{3} in series with L: ==1/C_{eq} = 1/C_{1} + 1/C_{2} + 1/C_{3}==; f = 1/(2π√(LC_{eq})). With C_{3} small, f is set mainly by C_{3} → better stability.", sec=S)
S = AD
P("If the primary winding of a transformer acts as the collector load and the secondary winding is connected to the base of the next stage transistor, this coupling is called",
  ["direct coupling", "collector-base coupling", "transformer coupling", "RC coupling"], 2,
  "==Transformer coupling==: impedance matching and high efficiency, but poor frequency response and bulky. RC coupling: best audio response; direct coupling: down to dc.", sec=S)
P("In a base-resistor biased silicon transistor circuit with β = 100 (V_{CC} = 6 V, R_{B} = 1000 kΩ, R_{C} = 2 kΩ), find the operating point (V_{CE}, I_{C}).",
  ["4.86 V, 0.57 mA", "3.9 V, 0.57 mA", "0.57 V, 3.9 mA", "0.57 V, 4.86 mA"], 0,
  "I_{B} = (6 − 0.7)/1 MΩ = 5.3 µA → I_{C} = 0.53 mA → V_{CE} = 6 − 0.53 × 2 = 4.94 V. The nearest option, and the key, is ==(A) 4.86 V, 0.57 mA== (those exact figures come from taking V_{BE} ≈ 0.3 V).\n• Fixed bias: I_{C} = β(V_{CC} − V_{BE})/R_{B}; V_{CE} = V_{CC} − I_{C}R_{C}. Stability factor S = 1 + β (poor).", fig=(29, 280, 445, 600, 765), sec=S)
P("A 9 V output rectifier based power supply would use which of the following as the filter capacitor?",
  ["mica capacitor", "electrolytic capacitor", "paper capacitor", "air capacitor"], 1,
  "Filters need large capacitance (hundreds–thousands of µF) at low voltage → ==electrolytic== (polarised).", sec=S)
P("The junction barrier potential across each junction in a silicon bipolar transistor is",
  ["1 eV", "0 V", "0.7 V", "1 V"], 2,
  "Si ≈ ==0.7 V==, Ge ≈ 0.3 V (barrier falls about 2 mV/°C).", sec=S)
P("If a Zener diode has a maximum Zener current of 40 mA and V_{Z} = 10 V, the maximum power dissipation is",
  ["0.4 mW", "40 mW", "40 W", "0.4 W"], 3,
  "P = V_{Z}I_{Zmax} = 10 × 0.04 = ==0.4 W==.", sec=S)
P("Refer to the circuit shown. State the condition of the diode.",
  ["bipolar", "forward biased", "reverse biased", "poorly bipolar"], 1,
  "The positive side of the supply reaches point A (the anode) through R_{2}, and the cathode returns through R_{L} → ==forward biased==.", fig=(31, 320, 225, 592, 355), sec=S)

S = DP
P("A discrete system is described by y(n) = 0.8y(n − 2) + x(n). The system belongs to which category?",
  ["FIR, non-recursive and 2nd order", "recursive system of 2nd order", "memoryless and linear system", "non-linear and non-recursive system"], 1,
  "Output depends on its own past value y(n − 2) → ==recursive (IIR)==; the highest delay is 2 → second order.", sec=S)
P("A causal LTI system has impulse response h(n) = (0.8)^{n}u(n). Its frequency response magnitude at ω = 0 is",
  ["10", "5", "0.8", "0.2"], 1,
  "H(e^{jω}) = 1/(1 − 0.8e^{−jω}); at ω = 0: 1/(1 − 0.8) = ==5==.", sec=S)
P("Two discrete time systems with impulse responses h_{1}(n) = δ(n − 1) and h_{2}(n) = δ(n − 2) are connected in cascade. The overall impulse response is",
  ["δ(n − 1) + δ(n − 2)", "δ(n − 4)", "δ(n − 3)", "δ(n − 1)δ(n − 2)"], 2,
  "Cascade = convolution; delays add → ==δ(n − 3)==. Parallel connection would add: δ(n − 1) + δ(n − 2).", sec=S)
P("The result of the convolution x(−t) ∗ δ(−t − t_{0}) is",
  ["x(t + t_{0})", "x(t − t_{0})", "x(−t + t_{0})", "x(−t − t_{0})"], 3,
  "δ(−t − t_{0}) = δ(t + t_{0}) (δ is even). Convolving with δ(t + t_{0}) shifts: g(t) = x(−t) → g(t + t_{0}) = ==x(−t − t_{0})==.", sec=S)
P("Two systems with impulse responses h_{1}(t) and h_{2}(t) are connected in cascade. The overall impulse response of the cascaded system is the",
  ["product of h_{1}(t) and h_{2}(t)", "sum of h_{1}(t) and h_{2}(t)", "convolution of h_{1}(t) and h_{2}(t)", "subtraction of h_{1}(t) from h_{2}(t)"], 2,
  "Cascade: h = h_{1} ∗ h_{2} (==convolution==), i.e. H = H_{1}H_{2}. Parallel: h_{1} + h_{2}.", sec=S)
P("The Fourier series of a real periodic function has only\n1. cosine terms if it is even\n2. sine terms if it is odd\n3. cosine terms if it is odd\n4. sine terms if it is even\nWhich of the above statements are correct?",
  ["1 and 2", "1 and 3", "2 and 4", "2 and 3"], 0,
  "==Even → a_{0} + cosine terms; odd → sine terms only==. Half-wave symmetry → odd harmonics only.", sec=S)
P("The input and output of a continuous time system are x(t) and y(t). Which of the following systems is causal?",
  ["y(t) = x(t − 2) + x(t + 4)", "y(t) = (t − 4)x(t + 1)", "y(t) = (t + 4)x(t − 1)", "y(t) = (t + 5)x(t + 5)"], 2,
  "Causal: output uses only present/past input. Only ==y(t) = (t + 4)x(t − 1)== uses a past value; the others need x(t + 4), x(t + 1), x(t + 5) — future inputs. (The (t + 4) factor only makes it time-varying.)", sec=S)
P("The bilateral Laplace transform of f(t) = 1 for a ≤ t ≤ b, and 0 otherwise, is",
  ["(a − b)/s", "e^{2}(a − b)/s", "(e^{−as} − e^{−bs})/s", "e^{s(a − b)}/s"], 2,
  "∫_{a}^{b} e^{−st}dt = ==(e^{−as} − e^{−bs})/s== (a pulse = u(t − a) − u(t − b)).", sec=S)
P("Consider the system y(n) = x(n) Σ_{k=−∞}^{∞} δ(n − 3k).\n1. The system is linear.  2. The system is non-linear.  3. The system is causal.  4. The system is non-causal.\nWhich statements are correct?",
  ["1 only", "2 only", "2 and 4 only", "1 and 3 only"], 3,
  "It multiplies x(n) by a fixed impulse train (keeps every 3rd sample) → ==linear== (time-varying) and memoryless, hence ==causal== → 1 and 3.", sec=S)
P("A finite duration sequence is given as x(n) = {2, 4, 0, 3} with the arrow (n = 0) under 4. The sequence decomposed into a sum of weighted impulses is",
  ["2δ(n + 1) + 4δ(n) + 3δ(n − 2)", "2δ(n) + 4δ(n − 1) + 3δ(n − 3)", "2δ(n) + 4δ(n − 1) + 3δ(n − 2)", "2δ(n + 1) + 4δ(n) + 3δ(n − 1)"], 0,
  "x(−1) = 2, x(0) = 4, x(1) = 0, x(2) = 3 → ==2δ(n + 1) + 4δ(n) + 3δ(n − 2)==.", sec=S)
P("Consider the following relations of the continuous time unit impulse:\n1. δ(t) = δ(−t)\n2. ∫ x(t)δ(t)dt = x(0) = 0\n3. δ(at) = δ(t)/|a|\nWhich relations are correct?",
  ["2 only", "1 and 2", "1 and 3", "2 and 3"], 2,
  "δ is even (1 ✓) and scales as 1/|a| (3 ✓). Sifting gives ∫x(t)δ(t)dt = x(0), not zero in general (2 ✗) → ==1 and 3==.", sec=S)

S = EC
P("In the series RL circuit (R = 10 Ω, L = 0.2 H), an exponential voltage v = 50e^{−100t} V is applied by closing the switch at t = 0. Find the resulting current.",
  ["5e^{−100t} − 5e^{−50t}", "5e^{−100t}", "−5e^{−100t} + 5e^{−50t}", "10e^{−100t}"], 2,
  "0.2 di/dt + 10i = 50e^{−100t}. Forced: i_{p} = Ae^{−100t} → A(−20 + 10) = 50 → A = −5. Natural: Ke^{−50t} (τ = L/R = 0.02 s). i(0) = 0 → K = 5 → ==i = −5e^{−100t} + 5e^{−50t} A==.", fig=(36, 210, 225, 650, 470), sec=S)
P("A series combination of R = 10 Ω and L = 20 mH carries a current i = 5cos(500t + 10°) A. Obtain the voltage v_{L} across the inductor.",
  ["50cos(500t + 10°)", "70.7cos(500t + 55°)", "50cos(500t + 100°)", "100sin(500t + 10°)"], 2,
  "X_{L} = 500 × 0.02 = 10 Ω → V_{L} = 50 V, leading the current by 90° → ==50cos(500t + 100°)==. (Total v = 70.7cos(500t + 55°) — option B is the source voltage.)", sec=S)
P("When two-port networks are cascaded, the parameters of the overall network are obtained by multiplying the individual",
  ["Z-parameter matrices", "Y-parameter matrices", "h-parameter matrices", "ABCD parameter matrices"], 3,
  "Cascade → ==multiply ABCD== (transmission) matrices. Series → add Z; parallel → add Y; series-parallel → add h.", sec=S)
P("In a series RLC circuit, setting R = 0 will produce",
  ["an overdamped response", "a critically damped response", "an underdamped response", "an undamped response"], 3,
  "ζ = (R/2)√(C/L) = 0 → ==undamped==: sustained oscillation at ω_{0} = 1/√(LC).", sec=S)
P("Find the Norton current for the circuit shown (10 A source in parallel with 5 Ω, in series with 4 Ω, across terminals a–b with R_{L} = 9 Ω).",
  ["0 A", "4.44 A", "5.56 A", "10 A"], 2,
  "Short a–b. Source transform: 10 A ∥ 5 Ω = 50 V in series with 5 Ω. Loop: I_{N} = 50/(5 + 4) = ==5.56 A==. R_{N} = 9 Ω (= R_{L}, so max power).", fig=(38, 262, 200, 645, 405), sec=S)
P("Find the value of R_{L} for maximum power transfer in the circuit shown.",
  ["2 Ω", "9 Ω", "7 Ω", "23 Ω"], 1,
  "Kill sources (12 V short, 2 A open): R_{th} = (6 ∥ 12) + 3 + 2 = 4 + 3 + 2 = ==9 Ω== = R_{L}.", fig=(38, 215, 620, 665, 780), sec=S)
P("Find the rms value of the full wave rectified sine wave shown (peak 10 V).",
  ["5 V", "7.071 V", "10 V", "14.14 V"], 1,
  "Full-wave rectified sine has the same rms as the sine: V_{m}/√2 = ==7.071 V==. Average = 2V_{m}/π = 6.37 V; form factor 1.11.", fig=(39, 212, 190, 650, 385), sec=S)
P("Maximum power is transferred when the load resistance is",
  ["equal to the source resistance", "equal to zero", "equal to half of the source resistance", "infinite"], 0,
  "==R_{L} = R_{s}== → P_{max} = V^{2}/(4R_{s}), efficiency 50 %. For ac: Z_{L} = Z_{s}*.", sec=S)
P("A DC power supply delivers 40 W of power to a resistive load. If the source generates a total of 50 W, what is the DC operating efficiency of the system?",
  ["40 %", "50 %", "80 %", "125 %"], 2,
  "η = 40/50 = ==80 %==.", sec=S)

S = EMF
P("Which one of the following is not used for impedance matching?",
  ["single stub", "quarter wave transformer", "attenuator", "double stub"], 2,
  "Stubs and the λ/4 transformer (Z_{0}' = √(Z_{0}Z_{L})) match lossless; an ==attenuator== only reduces signal level.", sec=S)
P("A lossless transmission line of length 0.5 m is operated at 300 MHz. Its electrical length in degrees is",
  ["90", "180", "270", "360"], 1,
  "λ = c/f = 1 m → l = λ/2 → βl = 360° × 0.5 = ==180°==.", sec=S)
P("A lossless transmission line with Z_{0} = 50 Ω is 30 m long and operates at 2 MHz. It is terminated with a load Z_{L} = 60 + j40 Ω. The normalized load impedance is",
  ["1 + j0.8", "1.2 + j0.8", "1.2 + j1.8", "0.2 + j0.8"], 1,
  "z_{L} = Z_{L}/Z_{0} = (60 + j40)/50 = ==1.2 + j0.8== (dimensionless — the Ω in the options is a slip).", sec=S)
P("The characteristic impedance of a lossy transmission line is",
  ["√[(R + jωL)(G + jωC)]", "√[(R + jωL)/(G + jωC)]", "√[(R + jωC)(G + jωL)]", "√[(R + jωC)/(G + jωL)]"], 1,
  "==Z_{0} = √(Z/Y) = √[(R + jωL)/(G + jωC)]==; propagation constant γ = √(ZY) (option A).", sec=S)
P("The skin depth (δ) for plane wave propagation in good conductors is",
  ["√(πfμσ)", "1/√(πfμσ)", "√(2πfμσ)", "√(πfμσ/2)"], 1,
  "==δ = 1/√(πfμσ)== = 1/α. Copper at 60 Hz: δ ≈ 8.5 mm; δ ∝ 1/√f.", sec=S)
P("Polarization of an electromagnetic wave is described by identifying the variation and orientation of the",
  ["magnetic field", "power density", "electric field", "Poynting vector"], 2,
  "Polarisation = path traced by the ==E vector== (linear, circular, elliptical).", sec=S)
P("For a uniform plane wave in medium 1, the incident electric field strength is 10 V/m and the incident magnetic field strength is 2 mA/m. The intrinsic impedance of medium 1 is",
  ["2 kΩ", "5 kΩ", "10 kΩ", "20 kΩ"], 1,
  "η = E/H = 10/(2 × 10^{−3}) = ==5 kΩ==. (Free space: 377 Ω.)", sec=S)
P("As per Poynting's theorem, which one of the following represents the ohmic power dissipated within the volume?",
  ["−∫(E^{2}/σ)dv", "−∫σE^{2}dv", "−∫σ^{2}E dv", "−∫(σ/E^{2})dv"], 1,
  "Ohmic loss density = J·E = ==σE^{2}==. Poynting: −∮(E × H)·dS = ∂/∂t∫(½εE^{2} + ½μH^{2})dv + ∫σE^{2}dv.", sec=S)
P("A current of 5 A passes through an inductor of 2 mH. The magnetic energy stored in the inductor in joules is",
  ["10 × 10^{−3}", "50 × 10^{−3}", "25 × 10^{−3}", "100 × 10^{−3}"], 2,
  "W = ½LI^{2} = ½ × 2 × 10^{−3} × 25 = ==25 × 10^{−3} J==.", sec=S)
P("Two magnetically coupled coils are connected in parallel. If the mutual flux opposes the individual fluxes, the equivalent inductance L_{T} is",
  ["(L_{1}L_{2} − M^{2})/(L_{1} + L_{2} − 2M)", "(L_{1}L_{2} + M^{2})/(L_{1} + L_{2} + 2M)", "(L_{1}L_{2} − M^{2})/(L_{1} + L_{2} + 2M)", "(L_{1}L_{2} + M^{2})/(L_{1} + L_{2} − 2M)"], 2,
  "Parallel: L = (L_{1}L_{2} − M^{2})/(L_{1} + L_{2} ∓ 2M); − for aiding, ==+ for opposing==. Series: L_{1} + L_{2} ± 2M.", sec=S)
P("A 10 cm long conductor carrying 50 A is placed perpendicular to a magnetic field of strength 1000 A/m (in air). Find the force on the conductor.",
  ["2.68 × 10^{−3} N", "6.28 × 10^{−3} N", "8.26 × 10^{−3} N", "8.86 × 10^{−3} N"], 1,
  "B = μ_{0}H = 4π × 10^{−7} × 1000 = 1.257 mT → F = BIl = 1.257 × 10^{−3} × 50 × 0.1 = ==6.28 × 10^{−3} N==.", sec=S)
P("The differential force on a current element I dl in a magnetic field B is",
  ["dF = I dl × B", "dF = I dl + B", "dF = I B × dl", "dF = I B + dl"], 0,
  "==dF = I dl × B== (Lorentz force on a current); for a straight wire F = BIl sin θ.", sec=S)
# Q113 skipped: same question as 2018 Q13.
P("The equation V_{emf} = ∮E_{m}·dl = ∮(u × B)·dl does not represent",
  ["motional emf", "flux-cutting emf", "alternator (generator) emf", "transformer emf"], 3,
  "(u × B) is the ==motional== (flux-cutting, generator) emf. Transformer emf = −∫(∂B/∂t)·dS, with a stationary loop.", sec=S)
P("Which one of the following is not a source of magnetic field?",
  ["a DC current in a wire", "a permanent magnet", "change of electric field", "an accelerated charge"], 3,
  "As per the key ==(D)==.\n• Note: strictly, all four produce a magnetic field — currents, magnets, displacement current (∂D/∂t) and any moving charge (an accelerated charge even radiates an EM wave). Learn the standard sources: currents (moving charges), magnetised material, changing E.", sec=S)
# Q116 skipped: same question as 2025 Q78.
P("A parallel plate capacitor with a supply voltage of 20 V holds a charge of 60 µC. The capacitance is",
  ["3 µF", "120 µF", "1200 µF", "30 µF"], 0,
  "C = Q/V = 60/20 = ==3 µF==.", sec=S)
P("The maximum electric field that a dielectric can withstand without electrical breakdown is its",
  ["capacitance", "dielectric strength", "inductance", "resistance"], 1,
  "==Dielectric strength== (kV/mm); air ≈ 3 kV/mm (30 kV/cm peak).", sec=S)
# Q119 skipped: same question as 2019 Q116.
P("As per Gauss's law, the total electric flux through any closed surface is equal to the",
  ["electric field intensity", "charge enclosed by that surface", "current enclosed by that surface", "energy enclosed by that surface"], 1,
  "∮D·dS = Q_{enc} → ==charge enclosed== (∮E·dS = Q/ε_{0}).", sec=S)

S = PS
P("Match the lighting scheme with the light received:\n(a) direct (b) semi-direct (c) general diffuse (d) semi-indirect (e) indirect\n1. 90–100 % downwards  2. equal upwards & downwards  3. 60–90 % upwards, rest downwards  4. 90–100 % upwards  5. 60–90 % downwards, rest upwards",
  ["5 4 3 2 1", "5 2 4 3 1", "1 5 2 3 4", "1 3 4 5 2"], 2,
  "Direct 90–100 % down (1); semi-direct 60–90 % down (5); general diffuse equal (2); semi-indirect 60–90 % up (3); indirect 90–100 % up (4) → ==1-5-2-3-4==.", sec=S)
P("How many points are permitted in a single (power) sub-circuit as per ISI standards?",
  ["4", "3", "2", "1"], 2,
  "As per the key ==2== — a power sub-circuit may carry at most two 15/16 A socket outlets.\n• Light/fan sub-circuits: up to 10 points or 800 W, whichever is less (IS 732).", sec=S)
P("If the total sensible heat and total latent heat of a room are 1,20,000 kJ and 60,000 kJ respectively, the sensible heat factor is",
  ["46 %", "56.67 %", "78 %", "66.67 %"], 3,
  "SHF = SH/(SH + LH) = 120000/180000 = ==66.67 %==.", sec=S)
P("Which of the following must be kept in mind while determining the size of the conductor for internal wiring of a circuit?",
  ["minimum size of conductor & voltage drop", "current carrying capacity & minimum size of conductor", "voltage drop & current carrying capacity", "minimum size of conductor, voltage drop and current carrying capacity"], 3,
  "==All three==: current rating (heating), voltage drop limit (IE rules: about 2–3 %), and the minimum permitted size (1.5 mm^{2} Cu for lights, 2.5/4 mm^{2} for power).", sec=S)
P("A 100 CP lamp is hung 5 m above the centre of a circular area of 8 m diameter. What will be the illumination at the centre of the area?",
  ["7.5 lux", "3.5 lux", "4 lux", "3 lux"], 2,
  "Directly below: E = I/h^{2} = 100/25 = ==4 lux==. At the edge: E = I cos^{3}θ/h^{2} with cos θ = 5/√41 → 1.95 lux.", sec=S)

S = RE
P("If ω is the angular velocity of the rotor, R the tip radius and V_{∞} the free stream wind speed, the tip speed ratio (λ) of a wind turbine is",
  ["λ = ωR/V_{∞}", "λ = V_{∞}/ω", "λ = ωR", "λ = V_{∞}/(ωR)"], 0,
  "TSR = blade-tip speed/wind speed = ==ωR/V_{∞}==. Optimum TSR ≈ 6–8 for 3-blade HAWTs; Savonius ≈ 1.", sec=S)
P("Maximum Power Point Tracking on a solar panel is obtained at the",
  ["open circuit voltage (V_{OC}) on the V–I characteristic", "short circuit current (I_{SC}) on the V–I characteristic", "product of V_{OC} and I_{SC}", "point where the product of voltage and current is at its absolute peak on the V–I characteristic"], 3,
  "MPP = the knee where ==V × I is maximum== (V_{mp} ≈ 0.8V_{OC}). V_{OC} × I_{SC} is only the ideal rectangle; FF = P_{max}/(V_{OC}I_{SC}). Methods: P&O, incremental conductance.", sec=S)
P("Which of the following is the primary driving source responsible for the formation of wind?",
  ["ocean currents", "the rotation of the moon", "uneven heating of the atmosphere by the sun", "geothermal heat"], 2,
  "Wind is indirect ==solar energy==: unequal heating creates pressure differences (about 1–2 % of solar energy becomes wind). Earth's rotation (Coriolis) deflects it.", sec=S)
P("Which of the following are characteristics of the Savonius rotor of a wind energy system?",
  ["self starting only", "low speed only", "low speed and low efficiency", "self starting, low speed and low efficiency"], 3,
  "Savonius (drag-type VAWT, S-shaped): ==self-starting, low speed (TSR ≈ 1), low efficiency (C_{p} ≈ 0.15–0.3)== but high starting torque. Darrieus: lift-type, not self-starting.", sec=S)
P("According to Betz theory, the maximum limit for the power coefficient is",
  ["0.753", "1", "0.333", "0.593"], 3,
  "C_{p,max} = 16/27 = ==0.593==, reached when the downstream speed is V/3 (axial induction a = 1/3).", sec=S)
P("V2G technology allows EV users to",
  ["only consume electricity", "store electricity only", "buy and sell electricity to the grid", "stop charging completely"], 2,
  "Vehicle-to-Grid: ==bidirectional== — charge when cheap, feed back to the grid at peak (frequency support, peak shaving).", sec=S)
P("Ni-Cd batteries typically operate over a temperature range of",
  ["0 °C to 50 °C", "−10 °C to 60 °C", "−40 °C to 85 °C", "−20 °C to 40 °C"], 2,
  "As per the key ==−40 °C to 85 °C== — Ni-Cd's wide temperature tolerance (about −40 °C to +60 °C or more, by maker) is its well-known strength. Drawbacks: memory effect, toxic cadmium. Cell voltage 1.2 V.", sec=S)
P("In vehicle performance analysis using standard drive cycles, why are drive cycles important in power train design?",
  ["they find the maximum battery voltage required for the vehicle", "they represent real traffic conditions and help to identify the most frequently used operating region of tractive effort", "they are used only to calculate maximum vehicle speed under ideal conditions", "they eliminate the need for aerodynamic drag consideration"], 1,
  "Drive cycles (e.g. NEDC, WLTP, Indian MIDC) give speed-versus-time profiles of ==real driving==, so the motor/battery is sized for the most-used torque–speed region.", sec=S)
P("During vehicle acceleration, the supercapacitor primarily provides",
  ["long term energy supply", "rapid power delivery", "battery charging", "grid synchronization"], 1,
  "Supercapacitor: high POWER density, low energy density → ==rapid power bursts== in acceleration and quick capture in regenerative braking; the battery supplies the energy.", sec=S)
P("Assertion [A]: A fuel cell can operate on methanol, ethanol and natural gas.\nReason [R]: These fuels are rich in oxygen and carbon and can be reformed to extract CO_{2}.",
  ["both [A] and [R] are true, and [R] explains [A]", "both [A] and [R] are true but [R] does not explain [A]", "[A] is true, [R] is false", "[A] is false, [R] is true"], 2,
  "[A] true. [R] false — these fuels are rich in ==HYDROGEN== and are reformed to extract H_{2}, not CO_{2} (CO_{2} is a by-product).", sec=S)
P("What is the maximum or peak intensity of direct solar radiation reaching the earth's surface on a clear day at sea level?",
  ["1500 W/m^{2}", "1000 W/m^{2}", "2000 W/m^{2}", "1250 W/m^{2}"], 1,
  "About ==1000 W/m^{2}== (the STC rating for PV panels). Outside the atmosphere: solar constant ≈ 1367 W/m^{2}.", sec=S)
P("The correct statement about plastic solar cells with nanotechnology is",
  ["they are more efficient than conventional semiconductor solar cells and require high vacuum fabrication", "they are cheaper to manufacture, but have lower efficiency than semiconductor solar cells", "they can only be fabricated under high vacuum and very high temperatures (400 °C – 1400 °C)", "they use only inorganic semiconductors without any polymer material"], 1,
  "Organic/polymer cells: printable at low temperature, flexible and ==cheap, but less efficient== and less stable.", sec=S)
P("Which of the following are types of photovoltaic (PV) cell technologies?",
  ["amorphous silicon, polycrystalline silicon and single crystal silicon", "coal, natural gas and petroleum", "biomass, geothermal and hydropower", "diesel, petrol and kerosene"], 0,
  "Si PV: ==mono (≈ 20–24 %), poly (≈ 15–18 %), amorphous thin film (≈ 6–10 %)==. Others: CdTe, CIGS, perovskite.", sec=S)
P("Match the energy source with its CO_{2} emission (g/kWh): (a) coal (b) wind (c) solar photovoltaic (d) diesel — 1. 9  2. 955  3. 167  4. 772",
  ["3 2 4 1", "2 1 3 4", "4 3 1 2", "1 4 2 3"], 1,
  "Coal highest (955), diesel 772, PV ≈ 167 (life-cycle, from manufacture), wind lowest ≈ 9 → ==2-1-3-4==.", sec=S)
# Q140 skipped: same question as 2024 Paper III Q20.
S = PE
P("In a chopper fed separately excited DC motor, the speed range for regenerative braking is",
  ["K_{m}/(V_{s} + I_{a}R_{a}) : I_{a}r_{a}", "(1 − α)V_{a}/I_{a} + r_{a} : E_{a}/I_{a}", "[(1 − α)V_{a} + I_{a}r_{a}]/K_{m} : L_{a} di/dt", "(V_{s} + I_{a}r_{a})/K_{m} : I_{a}r_{a}/K_{m}"], 3,
  "Regeneration: E = K_{m}ω = (1 − α)V_{s} + I_{a}r_{a}. α = 0 → ω_{max} = (V_{s} + I_{a}r_{a})/K_{m}; α = 1 → ω_{min} = I_{a}r_{a}/K_{m} → ==option D==.", sec=S)
P("Half controlled 3-phase converter fed DC drives are employed up to ______ rating applications in practice for ______ quadrant operation.",
  ["250 HP, second", "125 HP, first", "200 HP, second", "325 HP, first"], 1,
  "As per the key ==125 HP, first quadrant==. Half-controlled (semi) converters cannot invert, so they give one-quadrant drives; they have a better power factor than full converters.", sec=S)
P("The maximum torque capability of a self controlled synchronous motor is limited by the",
  ["rotor Cu loss", "converter current rating", "mechanical bearing friction", "supply frequency"], 1,
  "In self-control mode the motor cannot pull out (no hunting), so torque is limited only by the ==converter's current rating==.", sec=S)
P("When operated with variable frequency, a synchronous motor has which advantages over an induction motor?\n(i) it is free from torque oscillations\n(ii) it has very good efficiency\n(iii) the line power factor can be improved by varying excitation\n(iv) in certain cases the inverter can be simpler because load commutation is possible",
  ["(i), (ii) and (iii)", "(i), (ii), (iii) and (iv)", "(i), (iii) and (iv)", "(ii), (iii) and (iv)"], 1,
  "==All four==: an over-excited motor gives leading pf, so a simple load-commutated inverter (LCI) can be used, without forced commutation.", sec=S)
P("In a 3φ induction motor drive with rated voltage V and frequency f, when the motor operates below base speed with constant V/f control at frequency Kf, the terminal voltage will be KV, where K satisfies",
  ["0 ≤ K ≤ 1", "1 ≤ K ≤ 2", "1 ≤ K ≤ 0", "2 ≤ K ≤ 1"], 0,
  "Below base speed → f < rated → ==0 ≤ K ≤ 1== (constant flux, constant torque region). Above base speed V stays at rated (field weakening, constant power).", sec=S)
P("In DC motor drives, match the following: (a) shunt motor drive (b) series motor drive (c) separately excited motor drive (d) compound motor drive — 1. T = K_{e}K_{f}I_{a}^{2}  2. ω_{m} = V/K_{e}^{φ} − R_{a}T/(K_{e}^{φ})^{2}  3. ω_{m} = (V − I_{a}R_{a})/[K_{e}(φ_{sh} ± φ_{se})]  4. K_{e}φ = K and T = KI_{a}",
  ["4 3 2 1", "1 4 3 2", "3 2 1 4", "2 1 4 3"], 3,
  "Shunt: linear speed–torque (2); series: T ∝ I_{a}^{2} (1); separately excited: constant flux, T = KI_{a} (4); compound: φ_{sh} ± φ_{se} (3) → ==2-1-4-3==.", sec=S)
P("The primary disadvantages of phase controlled converter fed motor drives are\n(a) constant air gap flux operation\n(b) field time constant 10 to 100 times the armature time constant\n(c) reactive power consumption\n(d) generation of harmonics",
  ["(a) and (b)", "(a), (b) and (c)", "(c) and (d)", "(b), (c) and (d)"], 2,
  "Phase control draws ==lagging reactive power (pf ∝ cos α) and injects harmonics== into the supply.", sec=S)
P("An electric drive shows load torque increasing with speed. This load is most likely a",
  ["conveyor", "lathe machine", "fan", "hoist"], 2,
  "As per the key ==fan== — the only option whose torque rises with speed (a fan's torque actually rises as ω^{2}).\n• Load types: hoist, conveyor → constant torque; lathe, coiler → constant power (T ∝ 1/ω); fan, pump, blower → T ∝ ω^{2}; viscous friction → T ∝ ω.", sec=S)
P("What is the effect when the viscous friction coefficient is negligible in an electrical motor-load drive system?",
  ["no oscillations", "shaft breaks", "no effect", "smooth operation"], 3,
  "As per the key ==smooth operation== — with B ≈ 0 there is no speed-proportional loss torque, so J dω/dt = T − T_{L} alone sets the motion.\n• Remember: viscous friction B is the main mechanical damping term; very low B means less damping of speed oscillations, which the electrical side must provide.", sec=S)
P("A single-phase full-wave ac voltage controller has a resistive load R = 5 Ω and an ac source of 230 V, 50 Hz. The delay angles of T_{1} and T_{2} are π/2. Calculate the rms output voltage.",
  ["207.073 V", "230 V", "162.635 V", "325.269 V"], 2,
  "V_{o} = V_{s}√[(1/π)(π − α + sin 2α/2)] = 230√(1/2) = ==162.6 V==.", sec=S)
P("For a 1φ half bridge inverter, the output V_{01} = V_{s} and the output power = P. Then the corresponding values for a 1φ full bridge inverter are",
  ["V_{s}, P", "2V_{s}, P", "2V_{s}, 2P", "2V_{s}, 4P"], 3,
  "With the same dc link, a full bridge gives ==twice the output voltage → 4 × power== (P ∝ V^{2}).", sec=S)
P("In current limit control, the chopper is switched off when the load current reaches the",
  ["minimum current limit (I_{min})", "average current", "maximum current limit (I_{max})", "zero current"], 2,
  "Current-limit (hysteresis) control: OFF at ==I_{max}==, ON again at I_{min}; the frequency varies.", sec=S)
P("Forced commutation in a chopper circuit is required because",
  ["the load current is always zero", "the voltage is alternating", "a DC supply cannot naturally turn off an SCR", "the inductor blocks current completely"], 2,
  "A dc supply has no natural current zero, so the SCR must be ==turned off by an auxiliary commutation circuit==. Ac circuits use line (natural) commutation.", sec=S)
P("How is the switching-off action achieved in voltage source inverters that use Gate Turn-Off thyristors (GTOs)?",
  ["by applying a negative gate-current pulse", "by forcing the load current to zero using an auxiliary resonant circuit", "by applying a continuous positive gate-current pulse", "by reversing the polarity of the main DC voltage link"], 0,
  "GTO turns off with a large ==negative gate current== (turn-off gain ≈ 3–5).", sec=S)
# Q155 skipped: same question as 2018 Q180.
P("In dual converters,",
  ["both rectifiers provide positive current to the load", "both rectifiers provide negative current to the load", "one rectifier provides positive current to the load and the other provides negative current", "one rectifier provides positive current to the source and the other negative"], 2,
  "Two full converters in anti-parallel: ==one carries positive load current, the other negative== → four-quadrant operation (α_{1} + α_{2} = 180°). Circulating-current mode needs a reactor.", sec=S)
P("A single-phase full converter operates in the inversion mode when the firing angle α satisfies",
  ["0° < α < 90° with a purely R load", "90° < α < 180° and an external DC source is present in the load", "α = 90° exactly with a purely inductive load", "α = 0° with a capacitive filter"], 1,
  "V_{dc} = (2V_{m}/π)cos α goes negative for ==α > 90°==, and real power can flow back only if the load has a dc source (battery or motor back emf) to keep the current flowing.", sec=S)
P("A freewheeling diode is placed across the dc load.\n1. Input pf is improved.\n2. Load current waveform is improved.\n3. Overall converter efficiency improves.\nThe correct statements are",
  ["1, 3 only", "2, 3 only", "1, 2 only", "1, 2 and 3"], 3,
  "The FWD stops negative output voltage, so the inductive energy circulates in the load instead of returning to the supply → ==better pf, smoother current, higher efficiency== (all three).", sec=S)
P("Choose the right matches:\n1. BJT – voltage controlled device\n2. IGBT – current controlled device\n3. TRIAC – bidirectional AC switching device\n4. GTO – thyristor that can be turned off by a gate signal",
  ["1 and 2 are correct", "2 and 3 are correct", "3 and 4 are correct", "all are correct"], 2,
  "BJT is CURRENT-controlled and IGBT is VOLTAGE-controlled (1, 2 are swapped). ==3 and 4 are correct==.", sec=S)
P("Match the SCR state with its condition: (a) reverse blocking (b) forward blocking (c) forward conduction (d) reverse breakdown — 1. anode +ve w.r.t. cathode, gate triggered  2. anode −ve w.r.t. cathode, leakage current only  3. reverse voltage exceeds breakdown value  4. anode +ve w.r.t. cathode, gate not triggered",
  ["2 4 1 3", "2 4 3 1", "4 2 1 3", "4 3 1 2"], 0,
  "Reverse blocking → 2, forward blocking → 4, conduction → 1, reverse breakdown → 3 → ==2-4-1-3==.", sec=S)

S = PS
P("Protection of systems operating at high voltages against lightning is done by",
  ["rod gap arresters", "horn gap arresters", "multi gap arresters", "valve type arresters"], 3,
  "==Valve-type (non-linear SiC/ZnO) arresters== are used for HV systems; rod and horn gaps are crude, used only as backup or on low voltage.", sec=S)
P("Negative sequence relays are used to protect which equipment against unbalanced loading?",
  ["transmission lines and feeders", "generators and motors", "bus bars", "transformers"], 1,
  "Unbalance causes negative sequence currents that induce double-frequency currents in the rotor → overheating. ==Generators and motors== get negative sequence (I_{2}^{2}t) protection.", sec=S)
P("In a 3 phase, 4 wire 400/230 V system, a 100 W lamp is connected between one phase and neutral and a 150 W lamp between the second phase and neutral. If the neutral wire is disconnected accidentally, what will be the current through the lamps?",
  ["0.545 A", "0.454 A", "0.554 A", "0.445 A"], 1,
  "Without the neutral the lamps are in series across 400 V. R_{1} = 230^{2}/100 = 529 Ω, R_{2} = 230^{2}/150 = 352.7 Ω → I = 400/881.7 = ==0.454 A==. The 100 W lamp gets 240 V (it may fuse); the 150 W lamp gets 160 V.", sec=S)
P("An expression for the power loss in a uniformly loaded distributor fed at one end is (i = current per unit length, r = resistance per unit length, l = length)",
  ["p = i^{2}rl^{2}/3", "p = i^{3}rl^{2}/3", "p = i^{2}rl^{3}/3", "p = i^{2}rl^{4}/3"], 2,
  "∫_{0}^{l}(ix)^{2}r dx = ==i^{2}rl^{3}/3== = I^{2}R/3 with I = il, R = rl. Voltage drop = irl^{2}/2 = IR/2.", sec=S)
P("Unbalanced loading on a generator gives",
  ["circulation of positive sequence currents in the stator winding", "circulation of negative sequence currents in the stator winding", "circulation of zero sequence currents", "circulation of no current"], 1,
  "Unbalance → ==negative sequence currents in the stator==, whose field rotates backwards and induces 2f currents in the rotor (heating).", sec=S)
P("A synchronous capacitor supplies VARs during peak load and absorbs VARs during light load by operating in",
  ["over excited and under excited modes respectively", "under excited and over excited modes respectively", "constant excitation mode only", "zero excitation mode only"], 0,
  "Over-excited → leading (supplies VAR, raises voltage at peak load); under-excited → lagging (absorbs VAR at light load, prevents Ferranti rise) → ==over, then under==.", sec=S)
P("The peak value of the magnetizing inrush current in a transformer can be as high as",
  ["1 to 2 times full load current", "2 to 4 times full load current", "4 to 6 times full load current", "6 to 8 times full load current"], 3,
  "Inrush can reach about ==6–8 (even 10) times full load== current, rich in 2nd harmonic → differential relays use harmonic restraint.", sec=S)
P("Assertion [A]: During a disturbance in a synchronous generator, the system remains stable when the accelerating area exceeds the decelerating area.\nReason [R]: The equal area criterion states that for a synchronous machine to remain stable, the accelerating area must be equal to the decelerating area.",
  ["both [A] and [R] are true and [R] is the correct explanation of [A]", "both [A] and [R] are true but [R] is not the correct explanation of [A]", "[A] is false but [R] is true", "[A] is true but [R] is false"], 2,
  "Stable only if the available decelerating area ≥ the accelerating area. If A_{1} > A_{2}, the rotor goes past δ_{max} and loses step → ==[A] false, [R] true==.", sec=S)
P("For a lossless transmission line, P = (V_{1}V_{2}/X)sin δ. If P_{max} = 200 MW and the transmitted power is 100 MW, δ is",
  ["15°", "30°", "45°", "60°"], 1,
  "sin δ = 100/200 = 0.5 → ==δ = 30°==.", sec=S)
P("In the universal relay torque equation T = k_{1}I^{2} + k_{2}V^{2} + k_{3}VI cos(θ − τ) + k, an over current relay is obtained when",
  ["k_{1} = 0, k_{2} = 0 and the spring torque is k", "k_{1} = 0, k_{2} = 0 and the spring torque is −k", "k_{2} = 0, k_{3} = 0 and the spring torque is k", "k_{2} = 0, k_{3} = 0 and the spring torque is −k"], 3,
  "Overcurrent: only the current term → ==k_{2} = k_{3} = 0==, with the spring opposing (−k): T = k_{1}I^{2} − k. Directional: k_{1} = k_{2} = 0; impedance: k_{1}I^{2} − k_{2}V^{2}.", sec=S)
# Q171 skipped: same question as 2025 Q40.
P("Choose the correct methods for reducing corona loss: (1) using small diameter conductors (2) using large diameter conductors (3) using hollow conductors (4) using bundled conductors",
  ["(1) only", "(1), (3) only", "(1), (3), (4) only", "(2), (3), (4) only"], 3,
  "Corona falls when the surface gradient falls → ==larger effective diameter: large, hollow (ACSR expanded) or bundled conductors==; also more spacing.", sec=S)
P("A transformer rated 11 kV/0.4 kV, 500 kVA, 5 % reactance is connected to an infinite bus. Determine its short circuit MVA.",
  ["1 MVA", "5 MVA", "10 MVA", "20 MVA"], 2,
  "SC MVA = rated MVA/X_{pu} = 0.5/0.05 = ==10 MVA==.", sec=S)
P("Series compensation in EHV transmission lines is mainly used for which purpose?",
  ["to improve system stability", "to reduce fault level", "to improve voltage profile", "to replace phase modifiers"], 0,
  "Series capacitors cancel part of X → P_{max} = V^{2}/(X − X_{C}) rises → ==better stability and power transfer==. Risk: subsynchronous resonance.", sec=S)
P("Match the constants of a short transmission line: (a) A (b) B (c) C (d) D — 1. 1 (voltage ratio)  2. 0 (admittance)  3. 1 (current ratio)  4. Z (transfer impedance)",
  ["1 2 3 4", "1 4 2 3", "1 3 2 4", "4 3 2 1"], 1,
  "Short line: ==A = 1, B = Z, C = 0, D = 1== → 1-4-2-3. Always AD − BC = 1.", sec=S)
P("The per unit value of a 108 kV line-to-line voltage on a base of kV_{LL} = 120 kV is",
  ["0.8", "0.9", "0.7", "0.6"], 1,
  "108/120 = ==0.9 pu==.", sec=S)
P("Assertion [A]: Nowadays, simultaneous generation of electricity and steam for space heating in a thermal power station is advisable.\nReason [R]: A tremendous amount of waste heat is generated in a thermal power station.",
  ["[A] is true but [R] is false", "both [A] and [R] are true, and [R] is the correct explanation of [A]", "[A] is false; [R] is true", "both [A] and [R] are true, but [R] is not the correct explanation of [A]"], 1,
  "Cogeneration (CHP) uses the large condenser/exhaust heat (≈ 60 % of fuel energy) → overall efficiency up to 70–80 % → ==both true, R explains A==.", sec=S)
P("A generating station has a connected load of 43 MW, a maximum demand of 20 MW and generates 87.6 × 10^{6} units per annum. The demand factor and load factor are",
  ["0.365, 0.4", "0.365, 0.35", "0.465, 0.5", "0.465, 0.4"], 2,
  "DF = MD/connected load = 20/43 = ==0.465==. LF = 87.6 × 10^{6}/(20 × 10^{3} × 8760) = ==0.5==.", sec=S)
P("One gram of uranium-235 releases energy at the rate of 1 MW-day. To produce the same energy, the tonnes of coal needed in a thermal plant per day is about",
  ["8–10", "2–4", "6–8", "1–2"], 1,
  "1 g U-235 ≈ 8.6 × 10^{10} J ≈ the heat of about ==2.5–3 tonnes of coal== → 2–4 tonnes.", sec=S)
P("Which of the following statements are true about the reaction turbine?\n(1) A reaction turbine has fixed and moving blades.\n(2) In a reaction turbine the steam expands in the stationary nozzles (fixed blades) and attains a higher velocity.\n(3) A partial drop of pressure is used to allow the steam into the moving blades.",
  ["(2) only", "(1) and (2) only", "(1) and (3) only", "(1), (2) and (3)"], 3,
  "As per the key ==all three==: in a reaction (Parsons) turbine the pressure drops partly in the fixed blades (which act as nozzles) and partly in the moving blades. Degree of reaction = 50 % for Parsons. An impulse turbine drops all the pressure in the nozzles.", sec=S)

S = EM
P("Which of the following statements is/are correct about the parallel operation of alternators?\n(i) The terminal voltage (effective) of the incoming alternator must be the same as the bus bar voltage.\n(ii) The speed of the incoming machine must be such that its frequency need not equal the bus bar frequency.\n(iii) The phase of the alternator voltage must be identical with the phase of the bus bar voltage.",
  ["(i) and (ii) only", "(ii) and (iii) only", "(i) and (iii) only", "(ii) only"], 2,
  "Synchronising conditions: equal voltage, ==equal frequency==, same phase (and the same phase sequence). (ii) is false → ==(i) and (iii)==.", sec=S)
P("A hybrid VR stepping motor has 8 main poles which are castellated to have 5 teeth each. If the rotor has 50 teeth, calculate the stepping angle.",
  ["1.8°", "10°", "40°", "50°"], 0,
  "8 poles = 2-phase hybrid (4 steps per tooth pitch): step = 360°/(4 × 50) = ==1.8°== (200 steps/rev) — the most common hybrid stepper.", sec=S)
P("Find the stepping angle of a 3 phase, 24 pole PM stepper motor.",
  ["3°/step", "5°/step", "7°/step", "8.2°/step"], 1,
  "β = 360°/(m × N_{r}) = 360/(3 × 24) = ==5°==.", sec=S)
P("Synchronous motor speed is controlled by varying",
  ["field excitation", "supply frequency only", "both supply voltage and frequency", "supply voltage"], 1,
  "N_{s} = 120f/P → speed depends ==only on frequency== (excitation changes the pf, not the speed). In practice V/f is kept constant to hold the flux.", sec=S)
P("Assertion [A]: A switched reluctance motor is meant for continuous rotation.\nReason [R]: Closed loop control is generally essential for its optimal performance.",
  ["[A] and [R] are true but [R] is not the correct explanation of [A]", "[A] is true, [R] is false", "[A] and [R] are true and [R] is the correct explanation of [A]", "[A] is false, [R] is true"], 0,
  "SRM is a continuous-rotation motor (unlike a stepper). It needs rotor-position feedback for correct phase switching — true, but that is not WHY it rotates continuously → ==(A)==.", sec=S)
P("In a shaded pole single phase motor, the direction of rotation is",
  ["from shaded pole to unshaded pole", "from unshaded to shaded pole", "either (A) or (B)", "dependent on how the supply terminals are connected to the stator winding"], 1,
  "Flux in the shaded part (copper ring) lags → the field moves ==from the unshaded to the shaded part==. The rotation cannot be reversed simply by swapping the supply.", sec=S)
P("Assertion [A]: At standstill, a single phase induction motor develops zero starting torque.\nReason [R]: The forward and backward rotating fields produce equal and opposite torques at standstill.",
  ["[A] is true but [R] is false", "[A] is false, [R] is true", "both [A] and [R] are true and [R] is the correct explanation of [A]", "both [A] and [R] are true but [R] is not the correct explanation of [A]"], 2,
  "Double revolving field theory: at s = 1, T_{f} = T_{b} → ==zero net torque==; hence an auxiliary winding/capacitor is used for starting.", sec=S)
P("A dc series motor connected across an ac supply will",
  ["develop torque in the same direction", "not develop any torque", "draw dangerously high current", "develop a pulsating torque"], 0,
  "Field and armature currents reverse together, so T ∝ φI_{a} keeps ==the same direction== (universal motor principle), though the performance is poor without laminations.", sec=S)
P("In a squirrel cage induction motor, the rotor is",
  ["open circuited", "permanently short circuited", "temporarily short circuited", "wound with slip rings"], 1,
  "Cage bars are ==permanently shorted by end rings== — no external resistance can be added (unlike a slip-ring rotor).", sec=S)
P("A synchronous motor absorbing 60 kW is connected in parallel with a factory load of 240 kW at 0.8 lagging pf. If the combined load has a pf of 0.9, find the leading kVAR supplied by the motor.",
  ["30.4 kVAR", "35 kVAR", "38.2 kVAR", "39 kVAR"], 1,
  "Factory: Q = 240 × 0.75 = 180 kVAR lag. Total P = 300 kW at 0.9 → Q = 300 × 0.4843 = 145.3 kVAR. Motor supplies 180 − 145.3 = 34.7 ≈ ==35 kVAR leading==.", sec=S)
P("Identify the losses (I = AE, II = EF, III = FG) from the circle diagram shown.",
  ["I → fixed loss, II → rotor Cu loss, III → stator Cu loss", "I → rotor Cu loss, II → stator Cu loss, III → fixed loss", "I → stator Cu loss, II → fixed loss, III → rotor Cu loss", "I → rotor Cu loss, II → fixed loss, III → stator Cu loss"], 1,
  "At the short-circuit point A: output line to torque line = ==rotor Cu loss (AE)==; torque line to the base = ==stator Cu loss (EF)==; base to the axis = ==fixed (no-load) loss (FG)==.", fig=(72, 230, 190, 655, 448), sec=S)
P("A 3-phase, 6 pole, 50 Hz induction motor develops maximum torque at 940 rpm. The rotor resistance per phase is 0.1 Ω. Find the standstill rotor reactance.",
  ["0.5 Ω", "0.8 Ω", "1 Ω", "1.66 Ω"], 3,
  "N_{s} = 1000 rpm → s_{m} = 0.06 = R_{2}/X_{2} → X_{2} = 0.1/0.06 = ==1.67 Ω==.", sec=S)
P("What is the slip of an induction motor at starting?",
  ["s = 0", "s = 0.5", "s = 1", "s = ∞"], 2,
  "At standstill N = 0 → ==s = 1==. Braking (plugging): 1 < s < 2; generating: s < 0.", sec=S)
P("The advantage of an autotransformer over the equivalent two winding transformer is",
  ["no electrical isolation", "greater short circuit current", "higher excitation current", "lower leakage reactance"], 3,
  "==Lower leakage reactance== (better regulation), less copper, higher efficiency. No isolation and higher fault current are its DISADVANTAGES.", sec=S)
P("If the synchronous speed of a 4 pole induction motor is 1500 rpm and the rotor speed is 1470 rpm, the slip is",
  ["0.02", "0.03", "0.04", "0.05"], 0,
  "s = (1500 − 1470)/1500 = ==0.02==; rotor frequency = 1 Hz.", sec=S)
P("An ideal transformer has three windings: 100 turns on the primary (P), 160 turns on the secondary (S) and 60 turns on the tertiary (T). Winding S feeds 10 A to a pure resistive load, while a pure capacitive load across T takes 20 A. Find the primary current and its power factor, neglecting the magnetizing current.",
  ["16 A, pf = 0.6", "20 A, pf = 0.8", "30 A, pf = 0.6", "36 A, pf = 0.8"], 1,
  "Ampere-turn balance: active part = 160 × 10/100 = 16 A; reactive (leading) part = 60 × 20/100 = 12 A → I_{P} = √(16^{2} + 12^{2}) = ==20 A, pf = 16/20 = 0.8 leading==.", fig=(74, 230, 185, 645, 480), sec=S)
P("Match the DC generator type with its application: (a) shunt (b) series (c) differentially compound (d) cumulatively compound — 1. boosters in DC distribution  2. battery charging  3. electric railway traction  4. electric arc welding with drooping voltage characteristic",
  ["3 4 1 2", "2 1 4 3", "1 2 3 4", "4 3 2 1"], 1,
  "Shunt → battery charging (2); series → boosters (1); differential compound → arc welding (4); cumulative compound → traction/general supply (3) → ==2-1-4-3==.", sec=S)
P("In DC machines, a laminated core is used in the armature mainly to reduce",
  ["copper losses", "eddy current losses", "hysteresis losses", "mechanical losses"], 1,
  "Thin insulated laminations cut the eddy-current paths: P_{e} ∝ t^{2} → ==eddy current loss==. Silicon steel reduces hysteresis loss.", sec=S)
P("A shunt generator delivers 450 A at 230 V. The resistances of the shunt field and armature are 50 Ω and 0.03 Ω respectively. Calculate the armature voltage drop.",
  ["13 V", "13.3 V", "13.6 V", "13.9 V"], 2,
  "I_{sh} = 230/50 = 4.6 A → I_{a} = 454.6 A → drop = 454.6 × 0.03 = ==13.64 V== (E_{g} = 243.6 V).", sec=S)
P("In a DC generator, the effect of armature reaction on the main pole flux is to",
  ["reduce it", "distort it", "reverse it", "reduce and distort it"], 3,
  "Cross-magnetising effect ==distorts== the field (shifts the MNA forward); with saturation (and brush shift) it also ==demagnetises== (reduces) it. Remedy: compensating winding, interpoles.", sec=S)
