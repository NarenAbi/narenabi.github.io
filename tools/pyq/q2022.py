# TNPSC AE (Electrical) 2022 technical paper (CEEE/2022). P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")

S = RE
P("Sulphation in a lead-acid battery occurs due to",
  ["Heavy discharging", "Fast charging", "Incomplete charging", "Trickle charging"], 2,
  "If a battery is left undercharged (or discharged) for long, the soft lead sulphate on the plates hardens into large crystals that will not convert back → ==sulphation, caused by incomplete charging==.\n• Effects: higher internal resistance, lower capacity, white deposits on plates.\n• Prevented by regular full charging and equalising charges.", sec=S)
P("______ in the discharge rate, for a given battery, results in a ______ in the amount of electrical energy that can be delivered.",
  ["decrease, decrease", "decrease, increase", "increase, decrease", "increase, increase"], 2,
  "Faster discharge raises internal (I^{2}R and polarisation) losses and leaves less time for the acid to reach the inner plate area, so the usable capacity falls: ==increase, decrease== (Peukert effect).\n• Ah capacity is always quoted with a discharge time, e.g. C10 or C20.", sec=S)
P("At the gradient height, the shear force (of wind) is",
  ["minimum", "zero", "one", "maximum"], 1,
  "In the atmospheric boundary layer the wind speed rises with height because of friction with the ground. At the gradient height the speed becomes the free-stream (gradient) wind, so the velocity gradient and hence the ==shear force is zero==.\n• Power-law profile: V/V_{0} = (h/h_{0})^{α}, α ≈ 1/7 over open ground.", sec=S)
P("The practical efficiency obtained using wind mills is approximately in the range of",
  ["5 to 10%", "10 to 30%", "30 to 50%", "50 to 80%"], 1,
  "The theoretical (Betz) maximum is 59.3 %, but with blade, gear and generator losses, practical windmills reach only about ==10–30 %== overall (modern large turbines up to about 45 % rotor efficiency).", sec=S)
P("The wind intensity can be described by the",
  ["Reynolds Number", "Mach Number", "Froude Number", "Beaufort Number"], 3,
  "The ==Beaufort scale== (0 calm to 12 hurricane) describes wind strength from observed effects.\n• Reynolds: viscous flow; Mach: speed/speed of sound; Froude: open-channel flow.", sec=S)
P("Which one of the following statements is NOT true for a micro hydro scheme?",
  ["A complicated and sophisticated control scheme is used", "It has a capacity less than 100 kW", "It is used where a grid does not exist", "Power is generated for local use only"], 0,
  "Micro hydro (up to 100 kW) is simple, run-of-river and locally managed — it uses ==simple controls (e.g. an electronic load controller), not a sophisticated scheme==.\n• Classification (India): pico < 5 kW, micro up to 100 kW, mini 100 kW–2 MW, small up to 25 MW.", sec=S)
P("Which of the following causes the least pollution when burnt?",
  ["Petrol", "Diesel", "Coal", "Natural gas"], 3,
  "==Natural gas== (mostly methane) burns cleanly: almost no smoke, SO_{2} or ash, and the least CO_{2} per unit of energy among fossil fuels.\n• Coal is the most polluting.", sec=S)
P("A grid-interactive solar system",
  ["Always supplies power to the grid", "Always receives power from the grid", "Supplies and receives power from the grid as required", "Works only when the grid fails"], 2,
  "A grid-tied PV system exports surplus power by day and imports power at night or when generation is low → ==supplies and receives power as required== (net metering).\n• For safety it shuts down when the grid fails (anti-islanding).", sec=S)
P("The angle in the horizontal plane between the line due south and the horizontal projection of the normal to the inclined plane surface is the",
  ["Slope", "Solar Azimuth angle", "Surface Azimuth angle", "Zenith angle"], 2,
  "This is the ==surface azimuth angle (γ)== (0° facing south, east negative, west positive).\n• Solar azimuth: same, but for the sun's rays.\n• Slope (tilt, β): angle between the surface and the horizontal.\n• Zenith angle: between the sun's rays and the vertical.", sec=S)

S = AD
P("Assuming that all the flip-flops are reset initially, the count sequence observed at Q_{A} is (D_{A} = XNOR of Q_{B} and Q_{C}; Q_{A} → D_{B}, Q_{B} → D_{C})",
  ["0010111", "0001011", "0101111", "0110100"], 3,
  "States (Q_{A}Q_{B}Q_{C}): 000 → 100 → 110 → 011 → 101 → 010 → 001 → 000 (D_{A} = XNOR(Q_{B}, Q_{C}) each time).\nQ_{A} reads ==0 1 1 0 1 0 0==.\n• A shift register with XOR/XNOR feedback is a linear feedback shift register: 2^{n} − 1 = 7 states.", fig=(5, 130, 125, 700, 278), sec=S)
P("A race condition occurs in an asynchronous sequential circuit due to",
  ["the usage of more than 2 bits for state assignment", "more than one output in the circuit", "more than one change in state variables during a state transition", "use of T flip-flops in the circuit design"], 2,
  "When ==two or more state variables must change at once==, unequal delays decide which changes first — a race. If the final state depends on the order it is a critical race.\n• Cure: state assignment in which adjacent states differ in one bit only.", sec=S)
P("A 4 × 1 MUX is used to implement a 3-input Boolean function (I_{0} = A, I_{1} = A′, I_{2} = 1, I_{3} = 0, select s_{1} = B, s_{0} = C). The Boolean function F(A, B, C) implemented is",
  ["F(A, B, C) = Σ(1, 2, 4, 6)", "F(A, B, C) = Σ(1, 2, 6)", "F(A, B, C) = Σ(1, 5, 6)", "F(A, B′, C) = Σ(1, 5, 6)"], 0,
  "BC = 00 → F = A → minterm 100 = 4; BC = 01 → F = A′ → 001 = 1; BC = 10 → F = 1 → 010 = 2 and 110 = 6; BC = 11 → F = 0.\nF = ==Σ(1, 2, 4, 6)==.", fig=(5, 95, 683, 322, 875), sec=S)
P("A circuit that produces a periodic waveform at its output with only the dc supply voltage (no input signal) is",
  ["Amplifier", "Oscillator", "Rectifier", "Clipper"], 1,
  "An ==oscillator== converts DC power into a periodic AC output using positive feedback (Barkhausen: Aβ = 1, loop phase 0°).\n• An amplifier needs an input signal; a rectifier converts AC to DC.", sec=S)
P("The current gain of a Darlington pair and an emitter follower is ______ and ______, and the voltage gain is ______ and ______ respectively.",
  ["β, 2β, 1, 1", "2β, β, 2, 1", "β^{2}, β, 1, 1", "β, β^{2}, 1, 2"], 2,
  "Darlington: β_{D} ≈ β_{1}β_{2} = β^{2}; emitter follower: current gain ≈ β (more exactly 1 + β). Both are common-collector stages, so voltage gain ≈ 1.\nAnswer: ==β^{2}, β, 1, 1==.\n• Darlington: very high input impedance, V_{BE} ≈ 1.4 V.", sec=S)
P("A Class C amplifier is driven by a 200 kHz signal. The transistor is ON for 1 μs and the amplifier operates over 100% of its load line. If I_{C(sat)} = 100 mA and V_{CE(sat)} = 0.2 V, the average power dissipation is",
  ["0.4 mW", "4 mW", "40 mW", "4 W"], 1,
  "Power while ON = I_{C(sat)}V_{CE(sat)} = 0.1 × 0.2 = 20 mW.\nDuty cycle D = t_{on}/T = 1 μs × 200 kHz = 0.2.\nP_{avg} = 20 mW × 0.2 = ==4 mW==.\n• Class C: conduction < 180°, efficiency can exceed 90 %, used in tuned RF amplifiers.", sec=S)
P("______ circuit is used to provide negative feedback for neutralising the change in collector current.",
  ["Voltage divider bias", "Base bias", "Emitter feedback bias", "Collector feedback bias"], 3,
  "In ==collector feedback bias== R_{B} goes from the collector to the base: if I_{C} rises, V_{C} falls, so I_{B} falls and pulls I_{C} back.\n• Stability factor S = (1 + β)/(1 + βR_{C}/(R_{C} + R_{B})).\n• Voltage-divider bias gives the best stability; fixed (base) bias the worst (S = 1 + β).", sec=S)
P("The energy gap in a semiconductor",
  ["increases with temperature", "does not change with temperature", "decreases with temperature", "no energy gap will be there"], 2,
  "Lattice expansion makes the band gap ==decrease slightly with temperature== (Si: 1.21 eV at 0 K → 1.1 eV at 300 K; Ge: 0.785 → 0.72 eV).\n• E_{G}(T) ≈ E_{G0} − βT.", sec=S)
P("Assume that D_{1} and D_{2} are ideal diodes. The value of current I is",
  ["0 mA", "0.5 mA", "1 mA", "2 mA"], 0,
  "The source pushes 1 mA into the top node. D_{1} (top) is forward biased and shorts the upper 2 kΩ, so the current goes to the middle node and down through the lower 2 kΩ.\nD_{2} has its cathode at the middle node (higher potential, +2 V) and its anode at the bottom → reverse biased, so the current I through the diode string to the bottom is ==0 mA==.\n• Ideal diode: short when forward biased, open when reverse biased.", fig=(7, 200, 340, 640, 452), sec=S)
P("In an N type semiconductor, there are",
  ["No majority carriers", "Holes as majority carriers", "Immobile negative ions", "Immobile positive ions"], 3,
  "Each donor atom gives up an electron and stays fixed in the lattice as an ==immobile positive ion==. Electrons are majority carriers, holes minority.\n• P-type: immobile negative acceptor ions; holes majority.", sec=S)

S = EM
P("Salient pole alternators are used when the",
  ["speed of the alternator is low and medium", "power required is large", "speed of the alternator is high", "voltage generated is high"], 0,
  "Salient (projecting) pole rotors have many poles and large diameter, suited to ==low and medium speed== prime movers — hydro and diesel.\n• Cylindrical (non-salient) rotors: high speed turbo-alternators (2 or 4 poles, steam/gas turbines).\n• N = 120f/P.", sec=S)
P("In a generating synchronous machine carrying load,",
  ["E_{f} leads V_{t} by an angle δ", "E_{f} lags V_{t} by an angle δ", "E_{f} and V_{t} are in phase", "E_{f} and V_{t} are in phase opposition"], 0,
  "As a generator the rotor field is ahead of the resultant field, so ==E_{f} leads V_{t} by the load angle δ==. As a motor E_{f} lags V_{t}.\n• P = (E_{f}V_{t}/X_{s}) sin δ.", sec=S)
P("The maximum electrical power output of a synchronous generator is",
  ["V_{t}E_{f}/X_{s}", "V_{t}^{2}/X_{s}", "E_{f}^{2}/X_{s}", "X_{s}/(V_{t}E_{f})"], 0,
  "P = (V_{t}E_{f}/X_{s}) sin δ is maximum at δ = 90°: ==P_{max} = V_{t}E_{f}/X_{s}== (steady-state stability limit; per phase).\n• Salient pole: an extra reluctance term (V^{2}/2)(1/X_{q} − 1/X_{d}) sin 2δ.", sec=S)
P("In a synchronous machine, the induced emf phasor",
  ["leads the flux phasor by 90°", "is in phase with the flux phasor", "lags behind the flux phasor by 90°", "is in phase opposition to the flux phasor"], 2,
  "e = −N dΦ/dt: with Φ = Φ_{m} sin ωt, e = −NωΦ_{m} cos ωt, so the emf ==lags the flux by 90°==.", sec=S)
P("A 4 pole, 50 Hz induction motor is running at −2% slip. The actual speed of the rotor and its mode of operation is",
  ["1500 rpm motor", "1470 rpm motor", "1530 rpm induction generator", "1560 rpm alternator"], 2,
  "N_{s} = 120 × 50/4 = 1500 rpm; N = N_{s}(1 − s) = 1500 × 1.02 = ==1530 rpm==. Negative slip (above synchronous speed) means ==induction generator== action.\n• 0 < s < 1: motor; s > 1: braking (plugging); s < 0: generator.", sec=S)
P("The no load current drawn by a transformer is usually ______ percent of the full load current.",
  ["0.2 to 0.5", "2 to 5", "12 to 15", "20 to 30"], 1,
  "The no-load current (magnetising + core-loss components) is only about ==2–5 %== of full-load current, at a low p.f. (≈ 0.1–0.2).\n• For an induction motor it is much higher (25–40 %) because of the air gap.", sec=S)
P("The purpose of providing an iron core in a transformer is mainly",
  ["to provide support to windings", "to reduce hysteresis loss", "to reduce eddy current losses", "to decrease the reluctance of the magnetic flux path"], 3,
  "The high-permeability iron core gives a ==low-reluctance path==, so a small magnetising current produces the flux and the coupling between windings is tight.\n• Laminations reduce eddy-current loss; silicon steel reduces hysteresis loss.", sec=S)
P("In a 1100/200 V transformer, if the resistive and reactive drops (referred to the 200 V side) are 1 V and 5 V respectively, the % regulation when working at 0.8 p.f. (lagging) is",
  ["2%", "1.9%", "1.8%", "2.3%"], 1,
  "Regulation ≈ (IR cos φ + IX sin φ)/V_{2} = (1 × 0.8 + 5 × 0.6)/200 = 3.8/200 = ==1.9 %==.\n• For leading p.f. use (IR cos φ − IX sin φ).", sec=S)
P("A 25 kVA transformer has a voltage ratio of 3300/400 V. The primary and secondary currents will be",
  ["4.0 A, 33 A", "7.576 A, 62.5 A", "5.6 A, 66 A", "4.2 A, 58 A"], 1,
  "I_{1} = 25000/3300 = 7.576 A; I_{2} = 25000/400 = 62.5 A → ==7.576 A, 62.5 A==.\n• Currents are inversely proportional to voltages: I_{1}/I_{2} = V_{2}/V_{1}.", sec=S)
P("A 4 pole lap wound d.c. shunt motor has 60 armature slots and each slot contains 20 conductors. If the armature current is 50 A and the flux per pole is 23 × 10^{−3} Wb, determine the gross torque in N-m. Assume armature reaction reduces the flux by 5%.",
  ["417 Nm", "644 Nm", "208.5 Nm", "834 Nm"], 2,
  "Z = 60 × 20 = 1200; lap wound → A = P = 4. Φ = 0.95 × 0.023 = 0.02185 Wb.\nT = 0.159 ΦZI_{a}(P/A) = 0.159 × 0.02185 × 1200 × 50 × 1 = ==208.5 N-m==.\n• T = PΦZI_{a}/(2πA).", sec=S)
P("A 4 pole dc generator has 378 wave wound conductors in its armature. If the flux per pole is 0.02 Wb and the generator runs at a speed of 1000 rpm, the induced emf is",
  ["2.52 V", "25.2 V", "252 V", "2520 V"], 2,
  "Wave winding → A = 2. E = ΦZNP/(60A) = 0.02 × 378 × 1000 × 4/(60 × 2) = ==252 V==.", sec=S)
P("The air gap at the pole tips of a DC machine is kept more than that at the centre of the poles to reduce",
  ["reactance voltage", "effect of armature reaction", "losses of armature core", "noise of the machine"], 1,
  "Cross-magnetising armature reaction strengthens flux under one pole tip and weakens it under the other. A wider gap (more reluctance) at the tips limits this distortion → reduces the ==effect of armature reaction==.\n(The tick on the copy points between (B) and (C); (B) is the correct answer.)\n• Other remedies: compensating winding, interpoles, high-reluctance pole tips (chamfering).", sec=S)

S = CS
P("A mathematical model of the zero-order hold is",
  ["e^{−sT}", "1 − e^{−sT}", "(1 − e^{−sT})/s", "e^{−sT}/s"], 2,
  "The ZOH holds each sample for T seconds: its impulse response is u(t) − u(t − T), so ==G_{h0}(s) = (1 − e^{−sT})/s==.\n• It introduces a phase lag of ωT/2.", sec=S)
P("A good control system has all the following features except",
  ["good stability", "slow response", "good accuracy", "sufficient power handling capacity"], 1,
  "A good system is stable, accurate, ==fast== (not slow), has enough bandwidth and power handling, and rejects noise. So ==slow response== is not a desired feature.", sec=S)
P("The Routh array of a characteristic equation is given (first column: s^{4}: 9, s^{3}: 8, s^{2}: −4, s^{1}: 2, s^{0}: 1). The number of roots lying in the right half of the s-plane is",
  ["0", "1", "2", "3"], 2,
  "First column: +9, +8, −4, +2, +1 → sign changes + → − and − → + = ==2== right-half-plane roots.\n• Number of RHP roots = number of sign changes in the first column.", fig=(11, 172, 342, 268, 548), sec=S)
P("The given Bode plot (a single straight line falling at −20 dB/decade over the whole range) represents the transfer function",
  ["G(s) = 1/s^{2}", "G(s) = K/(s + 20)", "G(s) = K/[s(s + 5)]", "G(s) = 1/s"], 3,
  "A constant −20 dB/decade slope with no corner frequency is a single pole at the origin: ==G(s) = 1/s== (it crosses 0 dB at ω = 1).\n• 1/s^{2}: −40 dB/dec; K/(s + 20): flat, then −20 dB/dec after ω = 20.", fig=(11, 325, 694, 565, 840), sec=S)
P("The transfer function of a system is (3s^{2} + 4s + 4)/[(s + 2)^{2} + (s + 1)]. The characteristic equation is",
  ["3s^{2} + 4s + 4 = 0", "(s + 2)^{2} + (s + 1) = 0", "(3s^{2} + 4s + 4) + (s + 2)^{2} + (s + 1) = 0", "(s + 2)^{2}(s + 1) − (3s^{2} + 4s + 4) = 0"], 1,
  "The characteristic equation is ==denominator = 0==: (s + 2)^{2} + (s + 1) = 0, i.e. s^{2} + 5s + 5 = 0. Its roots are the poles.\n• Numerator = 0 gives the zeros.", sec=S)
P("The transfer function of a system is T(s) = K/[s^{3}(1 + sT)]. The type and order of the system are",
  ["2 and 3", "3 and 2", "3 and 3", "3 and 4"], 3,
  "Type = number of poles at the origin = 3; order = highest power of s in the denominator = 4 → ==type 3, order 4==.", sec=S)
P("The open loop transfer function of a feedback control system is G(s)H(s) = 1/(s + 1)^{3}. The gain margin of the system is",
  ["2", "4", "8", "16"], 2,
  "Phase crossover: −3 tan^{−1}ω = −180° → ω = √3 rad/s.\n|GH| = 1/(1 + 3)^{3/2} = 1/8 → GM = ==8== (18 dB).", sec=S)
P("Which of the following effects in a system is NOT caused by negative feedback?",
  ["Reduction in gain", "Increase in Bandwidth", "Increase in distortion", "Reduction in output impedance"], 2,
  "Negative feedback ==reduces distortion== (and noise) by the factor (1 + Aβ); it does not increase it. It also reduces gain, widens bandwidth and stabilises gain.\n• Voltage feedback lowers output impedance; series feedback raises input impedance.", sec=S)

S = EMF
P("A varying magnetic field linking a coil is given by φ = (1/3)λt^{3}. If at time t = 3 s the emf induced is 9 V, then λ is",
  ["zero", "1 Wb/s^{2}", "−1 Wb/s^{2}", "9 Wb/s^{2}"], 2,
  "e = −dφ/dt = −λt^{2}. At t = 3 s: 9 = −9λ → λ = ==−1 Wb/s^{3}== (the booklet writes the unit as Wb/s^{2}).\n• The minus sign is Lenz's law.", sec=S)
P("Which of the following field equations indicates that free magnetic charges do not exist?",
  ["H = (1/μ)(∇ × A)", "H = ∫ I dl × a_{R}/(4πR^{2})", "∇ · H = 0", "∇ × H = J"], 2,
  "==∇·H = 0== (∇·B = 0 in a uniform medium): magnetic field lines have no sources or sinks, so there are no magnetic monopoles.\n• (B) is the Biot–Savart law; (D) is Ampere's law in point form.", sec=S)
P("Statement A: Magnetic current consists entirely of a displacement component and no conduction component.\nStatement B: Magnetic flux lines are always continuous.",
  ["Both Statement A and Statement B are correct. Statement B is the correct explanation of Statement A", "Both statements are correct. But Statement B is not the correct explanation of A", "Statement A is true but B is false", "Statement A is False, but Statement B is true"], 0,
  "Since there are no free magnetic charges, there can be no magnetic conduction current; the only 'magnetic current' is the time-varying flux (displacement-like) term. Flux lines are closed and continuous (∇·B = 0) for the same reason → ==both true, and B explains A==.", sec=S)
P("The expression ∮ H · dl = ∫_{S} J · ds represents",
  ["Lenz's Law", "Maxwell equation", "Ampere's Law", "Faraday's Law"], 2,
  "This is ==Ampere's circuital law==: the line integral of H round a closed path equals the current enclosed.\n• Point form: ∇ × H = J (+ ∂D/∂t, Maxwell's correction).", sec=S)
S = EC
P("An ideal transformer has N_{2}/N_{1} = 10 (dots at the bottom of the primary and the top of the secondary; V_{1} and V_{2} both marked + at the top). The ratio V_{2}/V_{1} is",
  ["10", "0.1", "−0.1", "−10"], 3,
  "The dotted ends have the same polarity. V_{1} is measured + at the undotted end of the primary, V_{2} + at the dotted end of the secondary, so V_{2} = −(N_{2}/N_{1})V_{1} → ==V_{2}/V_{1} = −10==.\n• If both voltages are + at the dots, the ratio is +N_{2}/N_{1}.", fig=(14, 342, 100, 522, 258), sec=S)
S = EMF
P("A coil of 500 turns is linked by a flux of 0.2 mWb. If the flux is reversed in 0.01 s, then the emf induced in the coil is",
  ["200 V", "20 V", "2 V", "0.2 V"], 1,
  "Reversal means a change of 2 × 0.2 = 0.4 mWb.\ne = N dφ/dt = 500 × 0.4 × 10^{−3}/0.01 = ==20 V==.", sec=S)
P("The total electric flux is given by the expression φ_{E} = [1/(4πε_{0})] (q/R^{2}) (4πR^{2}). What can you say about the flux?",
  ["The flux is dependent on the radius R of the sphere", "The flux is independent of the radius R of the sphere", "The flux is inversely proportional to q", "The flux is directly proportional to ε_{0}"], 1,
  "R^{2} cancels: φ_{E} = q/ε_{0} — ==independent of the radius== (Gauss's law: flux depends only on the enclosed charge).", sec=S)
P("Find the potential difference between points p(1, −1, 0) and q(2, 1, 3) with E = 40xy i + 20x^{2} j + 2 k.",
  ["104", "105", "106", "107"], 2,
  "E is conservative: E = ∇(20x^{2}y + 2z), so V = −(20x^{2}y + 2z).\nV_{p} = −(20 × 1 × (−1) + 0) = 20 V; V_{q} = −(20 × 4 × 1 + 6) = −86 V.\nV_{pq} = V_{p} − V_{q} = ==106 V==.\n• V_{AB} = −∫_{B}^{A} E · dl.", sec=S)
P("If a vector field Q is solenoidal, which of these is true?",
  ["∮_{L} Q · dl = 0", "∮_{S} Q · dS = 0", "∇ × Q = 0", "∇ × Q ≠ 0"], 1,
  "Solenoidal means ∇·Q = 0, so by the divergence theorem ==∮_{S} Q·dS = 0== (net flux out of any closed surface is zero).\n• Irrotational (conservative): ∇ × Q = 0 and ∮ Q·dl = 0.", sec=S)
P("Given the field A = 3x^{2}yz a_{x} + x^{3}z a_{y} + (x^{3}y − 2z) a_{z}, it can be said that A is",
  ["Harmonic", "Divergenceless", "Solenoidal", "Conservative"], 3,
  "∇ × A: (x^{3} − x^{3}) a_{x} + (3x^{2}y − 3x^{2}y) a_{y} + (3x^{2}z − 3x^{2}z) a_{z} = 0 → ==conservative (irrotational)==.\n∇·A = 6xyz − 2 ≠ 0, so it is not solenoidal/divergenceless. (A = ∇(x^{3}yz − z^{2}).)", sec=S)
P("A potential difference V_{0} is applied to a mercury column in a cylindrical container. The mercury is now poured into another cylindrical container of half the radius and the same potential difference V_{0} is applied across the ends. As a result of this change of shape, the resistance will be increased",
  ["2 times", "4 times", "8 times", "16 times"], 3,
  "Volume is constant: half radius → area A/4 → length 4l.\nR = ρl/A → R′ = ρ(4l)/(A/4) = ==16 R==.\n• For a wire stretched to n times its length, R becomes n^{2} times.", sec=S)
P("The energy stored in the electric field (per unit volume) is",
  ["½ εE", "½ εE^{2}", "εE^{2}", "None"], 1,
  "Energy density w_{E} = ==½εE^{2}== = ½D·E J/m^{3}; total W = ½∫εE^{2} dv.\n• Magnetic: w_{H} = ½μH^{2}.", sec=S)

S = DP
P("The number of links required to connect 8 nodes in a mesh topology is",
  ["8", "16", "7", "28"], 3,
  "A full mesh of n nodes needs n(n − 1)/2 links = 8 × 7/2 = ==28==.\n• Each node needs n − 1 = 7 ports.\n• Star needs n links; ring n; bus one cable.", sec=S)


S = DP
P("The multiplexing technique that shifts each signal to a different carrier frequency is called",
  ["Frequency Division Multiplexing", "Time Division Multiplexing", "Both (A) and (B)", "Space Division Multiplexing"], 0,
  "In ==FDM== each signal modulates its own carrier, so the signals sit side by side in frequency (with guard bands) — e.g. radio, cable TV.\n• TDM gives each signal its own time slot; WDM is FDM for optical fibres.", sec=S)
P("Which of the following blocks is not a part of the PCM transmitter?",
  ["Sampling", "Quantization", "Encoder", "Decoder"], 3,
  "PCM transmitter: low-pass filter → sampler → quantiser → encoder. The ==decoder== belongs to the receiver (regenerator → decoder → reconstruction filter).", sec=S)
P("In pulse code modulation, when the number of quantization levels increases,",
  ["Noise decreases, cost reduces, BW decreases", "Noise decreases, cost increases, BW increases", "Noise increases, cost reduces, BW decreases", "Noise increases, cost increases, BW increases"], 1,
  "More levels L = 2^{n} → smaller step size → ==less quantisation noise==, but more bits per sample → ==higher bandwidth (BW = n f_{s}/2) and higher cost==.\n• SQNR ≈ 1.8 + 6n dB: every extra bit adds 6 dB.", sec=S)
P("If the DFT of a signal x_{1}(n) is X_{1}(k) and of x_{2}(n) is X_{2}(k), then the DFT of the circular convolution x_{1}(n) ⊛ x_{2}(n) is",
  ["X_{1}(k) X_{2}(k)", "X_{1}(k) + X_{2}(k)", "X_{1}(k) − X_{2}(k)", "X_{2}(k) − X_{1}(k)"], 0,
  "Circular convolution in time ↔ ==multiplication of DFTs==: X_{1}(k)X_{2}(k).\n• Linear convolution via DFT needs zero padding to length N_{1} + N_{2} − 1.\n• Multiplication in time ↔ (1/N) circular convolution of DFTs.", sec=S)
P("The value stored in RAM location 30H is 40H and the value stored in RAM location 40H is 10H. What will be the value in the accumulator after the following 8051 instructions are executed?\nMOV R0, #30H\nMOV A, @R0\nMOV R1, A\nMOV A, #7FH\nMOV @R1, A\nXCHD A, @R0",
  ["7FH", "4FH", "40H", "70H"], 3,
  "R0 = 30H; A = (30H) = 40H; R1 = 40H; A = 7FH; (40H) ← 7FH.\nXCHD A, @R0 swaps only the lower nibbles of A (7F) and (30H) (40): A = ==70H==, (30H) = 4FH.\n• XCH swaps full bytes; SWAP A swaps the nibbles inside A.", sec=S)
P("The seventh bit D_{7} of the control register in the 8255 is 1. It specifies that D_{6}–D_{0} determine",
  ["I/O functions in various modes", "Input mode", "Output mode", "Bit set/Reset mode"], 0,
  "D_{7} = 1 → I/O mode definition: the remaining bits set the ==modes (0, 1, 2) and input/output direction of ports A, B and C==.\n• D_{7} = 0 → bit set/reset (BSR) mode for individual port C bits.", sec=S)
P("Match the programmable devices with their use:\n(a) 8253 (b) 8255 (c) 8257 (d) 8279\n1. Programmable Keyboard and Display Interface 2. Direct Memory Access 3. Programmable Interval Timer/Counter 4. Parallel I/O",
  ["3 1 2 4", "3 4 2 1", "3 2 4 1", "2 3 4 1"], 1,
  "8253 → timer/counter (3); 8255 → parallel I/O (PPI) (4); 8257 → DMA (2); 8279 → keyboard/display (1).\nAnswer: ==3 4 2 1==\n• 8259: programmable interrupt controller; 8251: USART.", sec=S)

S = PE
P("To save energy during braking,",
  ["Dynamic braking is used", "Plugging is used", "Regenerative braking is used", "Mechanical braking is used"], 2,
  "In ==regenerative braking== the motor runs as a generator and returns energy to the supply (E > V), e.g. electric trains going downhill, lifts lowering loads.\n• Dynamic (rheostatic) braking wastes the energy in a resistor; plugging takes extra energy from the supply.", sec=S)
P("SMPS is used for",
  ["obtaining a controlled ac power supply", "obtaining a controlled dc power supply", "storage of dc power", "storage of ac power"], 1,
  "A switched-mode power supply gives a ==regulated (controlled) DC output== using high-frequency switching (buck, boost, flyback, forward…).\n• Advantages: small size, light, high efficiency (70–95 %); drawback: EMI/noise.", sec=S)
P("Statement A: A line-commutated inverter changes DC voltage into AC voltage.\nStatement B: A single phase half bridge inverter uses two thyristors.",
  ["Statements A and B are true. B explains A", "Statements A and B are true. B is not the explanation for A", "Statement A is true. Statement B is false", "Statement A is false and B is true"], 1,
  "A line-commutated inverter (a full converter with α > 90°) feeds DC power back into the AC mains — true. A half-bridge inverter has two switches — true. They are unrelated facts → ==both true, B does not explain A==.\n• Full-bridge inverter: four switches.", sec=S)
P("In a three phase bridge inverter, each step consists of",
  ["30°", "60°", "90°", "will depend on the firing angle"], 1,
  "A 3-phase bridge inverter has 6 switching steps per cycle: 360°/6 = ==60°== each (180° or 120° conduction modes).\n• 180° mode: 3 switches conduct at a time; 120° mode: 2 switches.", sec=S)
P("In a single phase half controlled converter, for continuous conduction, the freewheeling diode conducts for",
  ["π − α", "π", "α", "π + α"], 2,
  "In each half cycle the SCR–diode pair conducts from α to π; from 0 to α (when the source voltage reverses) the load current freewheels → the freewheeling diode conducts for ==α== per half cycle.", sec=S)
P("A step down dc–dc chopper has a resistive load of R = 15 Ω and input voltage V_{s} = 200 V. When the chopper is ON, its voltage drop is 2.0 V. The chopper frequency is 1 kHz. If the duty cycle is 50%, then the average output voltage is",
  ["100 V", "101 V", "99 V", "98 V"], 2,
  "V_{o} = D(V_{s} − V_{ch}) = 0.5 × (200 − 2) = ==99 V==.\n• The frequency does not matter for the average value; rms V_{o} = √D (V_{s} − V_{ch}) = 140 V.", sec=S)
P("The circuit shown is a",
  ["Step down chopper", "Half wave rectifier", "Step up chopper", "Full wave rectifier"], 0,
  "A DC source switched between A (connect) and B (freewheel) feeds an L–R load: the output is D × V_{in} → a ==step-down (buck) chopper==.\n• A step-up chopper has L in series with the source and the switch across the load.", fig=(19, 212, 638, 605, 792), sec=S)
P("Match List I (power electronic converter) with List II (applications):\n(a) Phase controlled AC–DC converters (b) AC voltage controller (c) Cycloconverter (d) Inverter\n1. High frequency induction heating 2. High power low speed AC drive 3. Ceiling fan regulator 4. Battery charge controller",
  ["4 3 2 1", "4 3 1 2", "3 4 2 1", "3 4 1 2"], 0,
  "Controlled rectifier → battery charging (4); AC voltage controller → fan regulator (3); cycloconverter → low-speed high-power drives (cement mills, ship propulsion) (2); inverter → high-frequency induction heating (1).\nAnswer: ==4 3 2 1==", sec=S)
P("Which of the following is used with an SCR to protect it from high dv/dt?",
  ["Snubber circuit", "Fuse", "Equalizing circuit", "Circuit breaker"], 0,
  "A ==snubber== (series R–C across the SCR) limits the rate of rise of voltage, preventing false turn-on.\n• di/dt protection: a small series inductor.\n• Over-current: fast-acting fuse/CB; over-voltage: MOV or Zener.", sec=S)
P("Match List I (parameters) with List II (devices):\n(a) Pinch-off voltage (b) Latching current (c) Softness factor (d) Soft and hard saturation\n1. Power diode 2. Power MOSFET 3. Power BJT 4. SCR",
  ["2 4 3 1", "1 3 4 2", "1 3 2 4", "2 4 1 3"], 3,
  "Pinch-off voltage → MOSFET/FET (2); latching current → SCR (4); softness factor (t_{b}/t_{a} in reverse recovery) → power diode (1); quasi (soft) and hard saturation → power BJT (3).\nAnswer: ==2 4 1 3==", sec=S)

S = PS
P("Consider the following statements. Which of them are correct?\n(1) Positive sequence currents are present in all types of faults.\n(2) Negative sequence currents are present in all unsymmetrical faults.\n(3) Zero sequence currents are present when the neutral of the system is grounded and the fault involves the ground.",
  ["1 and 2 only", "1 and 3 only", "2 and 3 only", "1, 2 and 3"], 3,
  "All three are true → ==1, 2 and 3==.\n• Symmetrical (3-φ) fault: positive sequence only.\n• L–L fault: positive and negative, no zero sequence.\n• L–G and L–L–G: all three (if the neutral is grounded).", sec=S)
P("A circuit breaker is essentially",
  ["an arc extinguisher", "a current interrupting device", "a power factor correcting device", "a device to neutralise the transient effects"], 1,
  "A circuit breaker is a mechanical switch that can make, carry and ==interrupt currents==, including fault currents, on command of a relay. Arc quenching is only the means of interruption.", sec=S)
P("Match List I (improvements in a transmission system) with List II (effects):\n(a) Increasing the spacing between conductors (b) Increased flashover voltage (c) Increasing sag in overhead line (d) Usage of guard ring\n1. Increases string efficiency 2. Reduces tension in the overhead line 3. Corona reduces 4. Safety factor of insulator increases",
  ["2 4 1 3", "4 1 2 3", "3 4 2 1", "4 2 3 1"], 2,
  "More spacing → less surface gradient → corona reduces (3); higher flashover voltage → higher safety factor of the insulator (4); more sag → less tension (2); guard ring → more uniform voltage across discs → string efficiency rises (1).\nAnswer: ==3 4 2 1==", sec=S)
P("The string efficiency of a high voltage line is around",
  ["100%", "80%", "40%", "10%"], 1,
  "Because of shunt capacitance to the tower, the disc nearest the conductor takes the largest voltage; practical string efficiency is about ==70–90 % (≈ 80 %)==.\n• String efficiency = V_{string}/(n × V_{disc nearest line}).", sec=S)
P("For a 400 kV line, the number of discs in an insulator string is around",
  ["37", "31", "25", "16"], 2,
  "Typical disc counts: 66 kV ≈ 5–6, 132 kV ≈ 9–10, 220 kV ≈ 14–15, ==400 kV ≈ 22–25==.", sec=S)
P("Large size steam plants and nuclear plants are suitable for",
  ["Peak loads", "Intermediate loads", "Base loads", "Both base and peak loads"], 2,
  "They have high capital cost, low running cost and are slow to start, so they run continuously on ==base load==.\n• Peak loads: hydro (pumped storage), gas turbines, diesel.", sec=S)
P("Determine the new per unit impedance Z_{pu,new} if the base MVA and base kV are both doubled and the old per unit impedance Z_{pu,old} is 0.1 on its own base values.",
  ["0.8", "0.2", "0.05", "0.01"], 2,
  "Z_{new} = Z_{old} × (MVA_{new}/MVA_{old}) × (kV_{old}/kV_{new})^{2} = 0.1 × 2 × (1/2)^{2} = ==0.05 pu==.\n• Base impedance Z_{b} = kV^{2}/MVA.", sec=S)
P("The location of a surge tank in a hydro electric power system is near the",
  ["Turbine", "Tailrace", "Reservoir", "Dam"], 0,
  "The surge tank is placed on the penstock as close as possible to the ==turbine (power house)== to absorb water hammer when the load changes suddenly.\n• It shortens the length of pipe that feels the pressure rise.", sec=S)

S = MI
P("Identify the element which is not a part of a data acquisition system.",
  ["Digital to Analog converter", "Filter", "Display", "Timer"], 2,
  "The paper's key is ==Display==. A data acquisition system acquires and converts signals: transducer → signal conditioning (amplifier, filter) → multiplexer → sample-and-hold → ADC, controlled by a timer/clock (a DAC may be used for control outputs). Display and recording are output devices outside the acquisition chain.", sec=S)
P("A signal has minimum and maximum values of −5 V and +5 V respectively. To record a 0.01 V change of the signal value, ______ length of A/D converter is required.",
  ["4 bit", "8 bit", "10 bit", "0 bit"], 2,
  "Range = 10 V; levels needed = 10/0.01 = 1000 → 2^{n} ≥ 1000 → n = ==10 bits== (1024 levels; resolution ≈ 9.8 mV).", sec=S)

S = EMF
P("A current carrying conductor is shown in Fig. (a) (current into the page, ⊗). It is brought into the magnetic field shown in Fig. (b) (field lines pointing downward). Then",
  ["it will experience a force from left to right", "it will experience a force from right to left", "it will experience a force from top to bottom", "it will experience no force"], 1,
  "F = I L × B. Take L into the page (−z) and B downward (−y): (−z) × (−y) = z × y = −x → the force acts ==from right to left==.\n• Fleming's left-hand rule (motor): First finger field, seCond finger current, thuMb motion.", fig=(25, 288, 662, 540, 795), sec=S)

S = MI
P("The variable-inductance type electrical transducer is the",
  ["LVDT", "Strain gauge", "Capacitive transducer", "Photovoltaic cell"], 0,
  "The ==LVDT== (linear variable differential transformer) changes the mutual inductance between its primary and two secondaries as the core moves → output ∝ displacement.\n• Strain gauge: variable resistance; photovoltaic cell: self-generating.", sec=S)
P("The nominal ratio of a current transformer is",
  ["Primary winding current/Secondary winding current", "Rated primary winding current/Rated secondary winding current", "Number of secondary winding turns/Number of primary winding turns", "(Primary winding current)^{2}/√(Secondary winding current)"], 1,
  "Nominal ratio K_{n} = ==rated primary current/rated secondary current== (e.g. 500/5).\n• Actual ratio R = I_{p}/I_{s} varies with load; ratio correction factor RCF = R/K_{n}; turns ratio n = N_{s}/N_{p}.", sec=S)
P("An electrodynamometer type of instrument finds its major use as",
  ["standard instrument only", "both as standard and transfer instrument", "transfer instrument only", "indicator type instrument"], 1,
  "It reads the same on AC and DC (true rms), so it is calibrated on DC and then used for AC: ==both a standard and a transfer instrument==.\n• Drawbacks: low sensitivity (weak field), high power consumption.", sec=S)
P("For a certain load, one of the wattmeters reads 20 kW and the other 5 kW after the voltage circuit of this wattmeter has been reversed. The power factor of the load is",
  ["0.1273 leading", "0.3273 leading", "0.3273 lagging", "0.1273 lagging"], 2,
  "The second reading is negative: W_{1} = 20, W_{2} = −5.\ntan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}) = √3 × 25/15 = 2.887 → φ = 70.9° → cos φ = ==0.3273 (lagging)==.\n• A negative reading means p.f. < 0.5; equal readings mean unity p.f.", sec=S)
P("A Maxwell's bridge is used to measure an inductive impedance. The bridge constants at balance are C_{1} = 0.01 μF, R_{1} = 470 kΩ, R_{2} = 5.1 kΩ and R_{3} = 100 kΩ. Find the series equivalent of the unknown impedance.",
  ["R_{x} = 1.09 kΩ, C_{x} = 0.01 μF", "R_{x} = 1.09 kΩ, L_{x} = 5.1 H", "L_{x} = 5.1 H, C_{x} = 0.01 μF", "L_{x} = 5.1 H, R_{x} = 0.109 kΩ"], 1,
  "Maxwell inductance–capacitance bridge (C_{1} ∥ R_{1} opposite the unknown):\nL_{x} = R_{2}R_{3}C_{1} = 5.1 × 10^{3} × 100 × 10^{3} × 0.01 × 10^{−6} = 5.1 H.\nR_{x} = R_{2}R_{3}/R_{1} = 5.1k × 100k/470k = 1.085 kΩ → ==R_{x} = 1.09 kΩ, L_{x} = 5.1 H==.\n• Suited to medium-Q coils (1 < Q < 10); Hay's bridge for high Q.", sec=S)
P("The power consumption of a PMMC instrument is typically about",
  ["0.25 W to 2 W", "0.25 mW to 2 mW", "25 μW to 200 μW", "0.25 μW to 2 μW"], 2,
  "PMMC meters have a strong permanent-magnet field, so they need very little power: about ==25–200 μW==.\n• They work on DC only, with a uniform scale and eddy-current damping.", sec=S)
P("The damping force acts on the moving system of an indicating instrument only when it is",
  ["moving", "stationary", "near its full deflection", "just starting to move"], 0,
  "Damping (air friction, fluid friction or eddy current) opposes motion and is proportional to velocity, so it acts ==only while the pointer is moving==; it does not change the final reading.\n• Critical (slightly under-) damping gives the quickest settling.", sec=S)

S = EC
P("In a delta connected three phase system, the relation between the line and phase values of voltage and current is",
  ["V_{L} = V_{ph}, I_{L} = √3 I_{ph}", "V_{L} = √3 V_{ph}, I_{L} = I_{ph}", "V_{L} = V_{ph}/√3, I_{L} = I_{ph}", "V_{L} = V_{ph}, I_{L} = I_{ph}/√3"], 0,
  "Delta: ==V_{L} = V_{ph}, I_{L} = √3 I_{ph}== (line current lags phase current by 30°).\n• Star: V_{L} = √3 V_{ph}, I_{L} = I_{ph}.\n• P = √3 V_{L}I_{L} cos φ in both.", sec=S)
P("The sum of the instantaneous voltages around a delta connected (balanced) supply is equal to",
  ["the maximum line voltage", "twice the maximum line voltage", "√2 times the rms value of the phase voltage", "zero"], 3,
  "Three equal voltages 120° apart add up to ==zero== at every instant, so no circulating current flows in the closed delta.\n• If one winding is reversed, the sum becomes twice the phase voltage.", sec=S)
P("The condition for reciprocity of two port networks is",
  ["A = D", "AD − BC = 1", "AD + BC = 1", "Δh = 1"], 1,
  "Reciprocity in ABCD parameters: ==AD − BC = 1==.\n• Symmetry: A = D.\n• Reciprocity: Z_{12} = Z_{21}, Y_{12} = Y_{21}, h_{12} = −h_{21}.", sec=S)
P("In an RLC parallel circuit, ______ and ______ are minimum at resonance.",
  ["current, admittance", "voltage, resistance", "voltage, impedance", "current, impedance"], 0,
  "At parallel resonance B_{L} = B_{C}, so admittance Y = G is minimum (impedance maximum = R) and the line ==current and admittance are minimum==.\n• Series resonance: impedance minimum, current maximum.", sec=S)
P("In a series RLC circuit, if C is increased, what happens to the resonant frequency?",
  ["It increases", "It remains the same", "It decreases", "It becomes zero"], 2,
  "f_{0} = 1/(2π√(LC)), so increasing C ==decreases== f_{0}.", sec=S)
P("A parallel RLC circuit has L = 2 H and C = 0.25 F. The value of R that will produce unity damping factor is",
  ["0.5 Ω", "1 Ω", "2 Ω", "4 Ω"], 2,
  "The booklet uses the damping factor (neper frequency) α = 1/(2RC). For α = 1: R = 1/(2 × 0.25) = ==2 Ω==.\n• Note: the damping ratio ζ = α/ω_{0} = (1/2R)√(L/C) would equal 1 at R = √2 Ω; ω_{0} = 1/√(LC) = 1.414 rad/s.\n• Series RLC: α = R/2L.", sec=S)
P("For the tank circuit shown, find the circulating current at resonance for a supply voltage of V volts (a.c.). Neglect any resistance of the circuit.",
  ["(VL/C)^{1/2}", "V(L/C)^{1/2}", "V(C/L)^{1/2}", "(VC/L)^{1/2}"], 2,
  "The circulating current flows between L and C: I = V/X_{L} = V/(ω_{0}L) with ω_{0} = 1/√(LC) → I = ==V√(C/L)==.\n• With no resistance the supply current at resonance is zero (infinite impedance).", fig=(30, 318, 162, 575, 348), sec=S)
P("In the circuit shown, find the current through the 5 Ω resistor (10 V source, 1 A current source and 5 Ω resistor all in parallel).",
  ["1A", "2A", "10A", "20A"], 1,
  "The ideal 10 V source fixes the voltage across the 5 Ω resistor: I = 10/5 = ==2 A==. The 1 A source only changes the current in the voltage source.", fig=(30, 245, 622, 600, 795), sec=S)
P("The voltage across the 30 Ω resistor in the circuit shown (40 V and 100 V sources opposing each other in a single loop with 8 Ω, 30 Ω and 2 Ω) is",
  ["30 V", "45 V", "18 V", "24 V"], 1,
  "Both sources have + at the top, so round the loop they oppose: net emf = 100 − 40 = 60 V.\nI = 60/(8 + 30 + 2) = 1.5 A → V_{30} = 1.5 × 30 = ==45 V==.", fig=(31, 232, 86, 592, 258), sec=S)
P("The Thevenin impedance of a network seen from the load terminals is (80 + j55) Ω. For maximum power transfer, the load impedance must be",
  ["(−80 + j55) Ω", "(−80 − j55) Ω", "(80 − j55) Ω", "(80 + j55) Ω"], 2,
  "For maximum power the load must be the ==complex conjugate== of Z_{th}: Z_{L} = 80 − j55 Ω. P_{max} = V_{th}^{2}/(4R_{th}).\n• If only a pure resistance is allowed: R_{L} = |Z_{th}|.", sec=S)
P("Find V_{3} if the current I in the circuit shown is 0.40 A (clockwise).",
  ["10 V", "15 V", "20 V", "30 V"], 3,
  "KVL clockwise: +50 (V_{1}) − 10 (the 10 V source, entered at +) − I(5 + 20) − V_{3} (entered at + from b to a) = 0.\n50 − 10 − 0.4 × 25 − V_{3} = 0 → V_{3} = ==30 V==.", fig=(31, 272, 658, 565, 812), sec=S)

S = RE
P("The simplest method of hydrogen production is",
  ["Biophotosynthesis", "Electrolysis of water", "Steam reforming of Methane", "Thermolysis of water"], 1,
  "==Electrolysis of water== (2H_{2}O → 2H_{2} + O_{2} using DC) is the simplest process and gives very pure hydrogen, though it needs a lot of electricity.\n• The cheapest commercial method is steam reforming of methane.", sec=S)
P("As load is increased on an open-circuited fuel cell,",
  ["its efficiency increases", "its output voltage remains unchanged", "its output voltage decreases", "its output voltage increases"], 2,
  "Activation, ohmic and concentration losses grow with current, so the cell ==voltage falls as load increases== (polarisation curve).\n• Open-circuit voltage of an H_{2}–O_{2} cell ≈ 1.23 V (ideal), about 1 V in practice.", sec=S)
P("As compared to a lead-acid cell, the efficiency of a nickel-iron cell is less due to its",
  ["Compactness", "Higher Internal Resistance", "Lower e.m.f.", "Smaller quantity of electrolytes used"], 1,
  "The Ni–Fe (Edison) cell has a ==higher internal resistance==, so more energy is lost: Ah efficiency ≈ 80 %, Wh efficiency ≈ 60 % (lead-acid ≈ 90 % and 75 %).\n• Ni–Fe: emf ≈ 1.2–1.4 V, rugged, long life; electrolyte KOH.", sec=S)
P("Which of the following statements is not true about battery storage?",
  ["It is a modular and portable source of energy", "The cost of battery storage is high", "It has prolonged life", "It has the ability of rapid switchover between charging and discharging operations"], 2,
  "Batteries have a ==limited life== (a few years or a limited number of cycles), so 'prolonged life' is not true. They are modular, portable, quick to switch between charge and discharge, but costly.", sec=S)
P("The Darrieus rotor is associated with",
  ["Tidal energy", "Nuclear energy", "Vertical axis wind turbine", "Horizontal axis wind turbine"], 2,
  "The Darrieus (egg-beater) rotor is a lift-type ==vertical axis wind turbine==: high efficiency but not self-starting.\n• Savonius: drag-type VAWT, self-starting, low efficiency.", sec=S)
P("If the speed of a wind stream remains unchanged while passing through the rotor,",
  ["a large power will be generated", "the flow is known as stalled flow", "the speed of the rotor will be very high", "zero power will be generated"], 3,
  "Power comes from the drop in the wind's kinetic energy: P = ½ṁ(V_{1}^{2} − V_{2}^{2}). If V_{2} = V_{1}, ==no power is extracted==.\n• Maximum extraction when V_{2} = V_{1}/3 (Betz limit 59.3 %).", sec=S)
P("An induction generator used in wind mills",
  ["cannot work in isolation", "can work in isolation", "should work in parallel with synchronous generators", "should work without synchronous generators"], 2,
  "The induction generator needs reactive (magnetising) power and a frequency reference from the grid, so it ==works in parallel with synchronous generators== (grid). In isolation it needs capacitor excitation (self-excited induction generator).", sec=S)
P("An Induction Generator Controller (IGC) controls",
  ["Only the voltage and not the frequency", "Only the frequency and not the voltage", "Both the voltage and frequency", "The power input to the generator"], 2,
  "In stand-alone micro-hydro schemes the IGC keeps the total electrical load constant by diverting surplus power to ballast (dump) loads, thereby regulating ==both voltage and frequency==.\n• An electronic load controller (ELC) does the same for synchronous generators.", sec=S)
P("For small schemes (less than 2 kW), (12–24 V) dc generation is desirable where",
  ["All loads are close to the generator", "All loads are far away from the generator", "Only lamp loads are used", "Only dynamic loads are used"], 0,
  "Low-voltage DC needs large currents, so line losses are high over distance; it suits only cases where ==all loads are close to the generator== (battery charging, lighting a nearby house).", sec=S)
P("A cylindrical parabolic concentrator requires",
  ["no tracking", "one axis tracking", "two axis tracking", "seasonal adjustment"], 1,
  "A parabolic trough focuses sunlight on a line (the receiver tube), so it needs ==one-axis tracking== (concentration ratio about 10–100).\n• Paraboloid dish and central tower (heliostats): two-axis tracking.\n• Flat-plate collectors: no tracking.", sec=S)
P("Global warming is mainly caused due to",
  ["Air Pollution", "Emission of heat from engines", "Emission of CO_{2} due to burning of fossil fuels", "Use of Nuclear Energy"], 2,
  "Greenhouse gases, chiefly ==CO_{2} from burning fossil fuels==, trap outgoing infrared radiation and warm the earth.\n• Other greenhouse gases: CH_{4}, N_{2}O, CFCs, water vapour.", sec=S)

S = AD
P("In the figure (two NAND gates; gate 1 inputs X_{2} and Q, gate 2 inputs X_{1} and the output of gate 1, gate 2 output = Q), with X_{1} = 1 and X_{2} = 1, the output Q remains",
  ["at 1", "at 0", "at its initial value", "unstable"], 2,
  "Gate 1: (X_{2}·Q)′ = Q′ (as X_{2} = 1). Gate 2: Q = (X_{1}·Q′)′ = (Q′)′ = Q.\nThe loop has two inversions, so it is a latch: Q ==stays at its initial value==.\n(The tick on the copy shows 'unstable'; that would be true only with an odd number of inversions in the loop, e.g. one NAND and one AND.)\n• This is the S′R′ (NAND) latch in its 'hold' state with both inputs 1.", fig=(34, 240, 742, 640, 842), sec=S)
P("The logic circuit shown in the figure (all NAND gates) realizes the function",
  ["XOR", "XNOR", "Half adder", "Full adder"], 0,
  "The input NANDs (both inputs tied) give X′ and Y′. The middle gates give (X′Y)′ and (XY′)′. The output NAND gives X′Y + XY′ = ==XOR==.\n• Minimum NAND-only XOR needs 4 gates; this circuit uses 5.", fig=(35, 198, 88, 602, 222), sec=S)
P("A direct coupled amplifier is used to amplify",
  ["frequencies below 100 Hz", "frequencies below 10 Hz", "frequencies above 10 kHz", "frequencies above 20 kHz"], 1,
  "With no coupling capacitors, a DC (direct-coupled) amplifier passes DC and very low frequencies — ==below about 10 Hz== — e.g. thermocouple and bio signals.\n• Drawback: drift (Q-point shifts with temperature).", sec=S)
P("Another name for a voltage to frequency converter is",
  ["Astable Multivibrator", "Monostable Multivibrator", "Phase lock loop", "Voltage controlled oscillator"], 3,
  "A ==voltage-controlled oscillator (VCO)== gives an output frequency proportional to the control voltage (e.g. IC 566).\n• A PLL contains a VCO, phase detector and low-pass filter.", sec=S)
P("The ideal op-amp has the following characteristics",
  ["R_{i} = 0, R_{o} = 0, BW = 0", "R_{i} = ∞, R_{o} = 0, BW = ∞", "R_{i} = 0, R_{o} = ∞, BW = ∞", "R_{i} = ∞, R_{o} = ∞, BW = ∞"], 1,
  "Ideal op-amp: ==R_{i} = ∞, R_{o} = 0, BW = ∞==, open-loop gain = ∞, CMRR = ∞, slew rate = ∞, zero offset.\n• Practical 741: R_{i} ≈ 2 MΩ, R_{o} ≈ 75 Ω, A ≈ 2 × 10^{5}, slew rate 0.5 V/μs.", sec=S)
P("What happens when the emitter bypass capacitor gets open circuited in a CE amplifier?",
  ["No change in the output voltage", "AC base voltage decreases", "AC base voltage increases", "AC base voltage becomes zero"], 2,
  "Without the bypass capacitor R_{E} is unbypassed: negative feedback rises, gain falls sharply (A_{v} ≈ −R_{C}/R_{E}) and the input impedance at the base rises to about β(r_{e} + R_{E}). The base now loads the source less, so the ==AC base voltage increases== (while the output falls).", sec=S)
P("The frequency of oscillation of the oscillator circuit shown (three RC sections, series C and shunt R) is",
  ["1/(2π√6 RC)", "1/(2πRC)", "1/(√6 RC)", "√6/(2πRC)"], 0,
  "RC phase-shift oscillator with three identical RC sections (high-pass, C in series and R to ground): ==f = 1/(2π√6 RC)==; the network gives 180° shift and attenuation 1/29, so the amplifier needs |A| ≥ 29.\n• With R in series and C to ground: f = √6/(2πRC).", fig=(36, 280, 330, 598, 448), sec=S)
P("A centre tap full-wave rectifier supplies a load of 1 kΩ. The ac voltage across the secondary is 200-0-200 V (rms). If the diode resistance is neglected, the d.c. load current is",
  ["18 A", "0.18 A", "0.9 A", "9 A"], 1,
  "Each half: V_{m} = 200√2 = 282.8 V. I_{dc} = 2V_{m}/(πR_{L}) = 2 × 282.8/(π × 1000) = ==0.18 A==.\n• PIV of each diode = 2V_{m} = 565.6 V; ripple factor 0.48; efficiency 81.2 %.", sec=S)
P("The V–I characteristic of the diode in the circuit is i = (V − 0.7)/500 A for V ≥ 0.7 V and 0 A for V < 0.7 V. With a 10 V source and a 1 kΩ series resistor, the current in the circuit is",
  ["10 mA", "9.3 mA", "6.67 mA", "6.2 mA"], 3,
  "With the diode on: V = 0.7 + 500i and 10 = 1000i + V → 10 = 1500i + 0.7 → i = 9.3/1500 = ==6.2 mA==.\n• Piecewise-linear model: cut-in 0.7 V plus 500 Ω bulk resistance.", fig=(37, 280, 192, 522, 308), sec=S)
P("What are the states of the three ideal diodes in the circuit shown?",
  ["D_{1} ON, D_{2} OFF, D_{3} OFF", "D_{1} OFF, D_{2} ON, D_{3} OFF", "D_{1} ON, D_{2} OFF, D_{3} ON", "D_{1} OFF, D_{2} ON, D_{3} ON"], 0,
  "Assume D_{1} ON (node A = 0 V), D_{2} and D_{3} OFF.\nNode B (5 A source in): 5 = V_{B}/1 + (V_{B} − 0)/1 → V_{B} = 2.5 V.\nCheck: D_{2} anode at A (0 V) < cathode B (2.5 V) → OFF ✓; D_{3} cathode at B (+2.5 V), anode at ground → OFF ✓; D_{1} current = 10/1 + 2.5 = 12.5 A > 0 → ON ✓.\nAnswer: ==D_{1} ON, D_{2} OFF, D_{3} OFF==.", fig=(37, 148, 532, 708, 706), sec=S)

S = EM
P("The power factor correction capability of a loaded synchronous motor ______ with an increase in mechanical load.",
  ["decreases", "increases", "remains unchanged", "none of the above"], 0,
  "More load uses up more of the motor's rating for real power, leaving less for leading kVAR, so its ==p.f. correction capability decreases==.\n• A synchronous condenser (no-load motor) gives the most kVAR.", sec=S)
P("The main reason for using a hysteresis motor in high quality tape-recorders is that",
  ["its speed is constant", "it develops extremely steady torque and is able to synchronise any load", "it requires no centrifugal switch", "it is unaffected by mechanical vibration"], 1,
  "The hysteresis torque is constant from standstill to synchronous speed, so the motor runs ==very smoothly and pulls any load it can start into synchronism==, quietly — ideal for record players, tape recorders and clocks.", sec=S)
P("The synchronous speed of a 3 phase induction motor having 6 poles and running at 970 rpm when connected to a 50 Hz supply is",
  ["1500 rpm", "1000 rpm", "1200 rpm", "3000 rpm"], 1,
  "N_{s} = 120f/P = 120 × 50/6 = ==1000 rpm== (slip = 30/1000 = 3 %).", sec=S)
P("The power factor of a squirrel cage induction motor is",
  ["low at light loads", "low at heavy loads", "low at light and heavy loads", "low at rated load only"], 0,
  "At light load the current is mostly magnetising current (large because of the air gap), so the p.f. is ==low at light loads== (≈ 0.1–0.3 at no load) and about 0.8–0.9 near full load.", sec=S)
P("The starting current of an induction motor is five times the full load current while the full load slip is 4%. The ratio of starting torque to full load torque is",
  ["0.6", "0.8", "1.0", "1.2"], 2,
  "T_{st}/T_{fl} = (I_{st}/I_{fl})^{2} × s_{fl} = 5^{2} × 0.04 = ==1.0==.\n• With a star–delta starter it becomes one third of this.", sec=S)
P("In a small transformer the primary and secondary windings are of thin wires. In a short circuit test, if the frequency is increased to 100 Hz from 50 Hz (at the same current),",
  ["the copper losses will increase by four times", "the copper loss will reduce to one fourth", "the copper loss will remain the same", "the copper loss will be doubled"], 2,
  "Copper loss = I^{2}R. With thin wires the skin effect is negligible, so R does not change with frequency → the copper loss ==remains the same== at rated current.\n• Iron loss in the SC test is negligible because the applied voltage is low.", sec=S)
P("The DC generator that has the poorest voltage regulation is the",
  ["Shunt generator", "Series generator", "Flat-compounded generator", "Over-compounded generator"], 1,
  "A series generator's voltage rises steeply with load current (no load → almost zero), so its ==voltage regulation is the poorest==; it is used as a booster.\n• Flat compound: nearly equal no-load and full-load voltage.", sec=S)
P("A 10 kW, 250 V dc, 6 pole shunt generator runs at 1000 rpm when delivering full load. The armature has 534 lap connected conductors. Full load Cu loss is 0.64 kW. The total brush drop is 1 V. Determine the flux per pole. Neglect shunt current.",
  ["30 mWb", "90 mWb", "0.3 mWb", "0.9 mWb"], 0,
  "I_{a} = 10000/250 = 40 A; R_{a} = 640/40^{2} = 0.4 Ω.\nE = 250 + 40 × 0.4 + 1 = 267 V.\nLap → A = P = 6: Φ = 60AE/(PZN) = 60 × 267/(534 × 1000) = 0.030 Wb = ==30 mWb==.", sec=S)

S = CS
P("If there is a constant error in the output signals, derivative control will",
  ["reduce the error to zero", "reduce the error but not necessarily to zero", "have no effect on the error", "increase the error"], 2,
  "Derivative action responds only to the rate of change, de/dt. For a constant error de/dt = 0, so it has ==no effect on the error==.\n• Integral action removes steady error; derivative action improves damping and speed.", sec=S)
P("A lead compensator in a control system",
  ["speeds up the transient response and increases the margin of stability of the system", "slows down the transient response and increases the margin of stability of the system", "speeds up the transient response and decreases the margin of stability of the system", "slows down the transient response and decreases the margin of stability of the system"], 0,
  "Lead adds positive phase near crossover → larger phase margin (more stability) and higher bandwidth → ==faster transient response and more stability margin==.\n• Lag improves steady-state accuracy but slows the response.", sec=S)
P("The gain margin of a stable system",
  ["has a positive decibel value", "has a negative decibel value", "has zero decibel value", "has an imaginary decibel value"], 0,
  "For a stable (minimum-phase) system |GH| < 1 at the phase crossover, so GM = 20 log(1/|GH|) is a ==positive dB value==.\n• GM = 0 dB → marginally stable; negative → unstable.", sec=S)
P("In a Bode plot, the factor 1/(jω) in the transfer function gives a line having a slope of",
  ["−20 dB per octave", "−10 dB per octave", "−6 dB per octave", "−2 dB per octave"], 2,
  "1/(jω): −20 dB/decade = ==−6 dB/octave== (doubling of frequency), passing through 0 dB at ω = 1, with a constant phase of −90°.", sec=S)
P("The characteristic equation of a system is s^{3} + 3s^{2} + 2s + 5 = 0. The system is",
  ["unstable", "stable", "partially stable", "marginally stable"], 1,
  "Routh: s^{3}: 1, 2; s^{2}: 3, 5; s^{1}: (6 − 5)/3 = 1/3; s^{0}: 5. No sign change → ==stable==.\n• Shortcut for s^{3} + as^{2} + bs + c: stable if ab > c (here 6 > 5).", sec=S)
P("In the Bode plot of a unity feedback control system, the phase of G(jω) at the gain crossover frequency is −125°. The phase margin of the system is",
  ["−125°", "125°", "+55°", "−55°"], 2,
  "PM = 180° + ∠G(jω_{gc}) = 180° − 125° = ==+55°== (stable).", sec=S)
P("A negative feedback closed loop system is supplied with an input of 10 V. The system has a forward gain of 1 and a feedback gain of 1. The output voltage is",
  ["2.5 V", "5 V", "10 V", "20 V"], 1,
  "C/R = G/(1 + GH) = 1/(1 + 1) = 0.5 → output = 0.5 × 10 = ==5 V==.", sec=S)
P("If a system has two real and equal characteristic roots, it is described as",
  ["having no damping", "being critically damped", "being underdamped", "being overdamped"], 1,
  "Real, equal roots → ζ = 1 → ==critically damped==.\n• ζ > 1: real, unequal (overdamped); 0 < ζ < 1: complex conjugate (underdamped); ζ = 0: imaginary (undamped).", sec=S)
P("The characteristic equation of a closed loop system is s^{2} + 2s + 2 = 0. Then the system is",
  ["over damped", "critically damped", "under damped", "undamped"], 2,
  "ω_{n}^{2} = 2 → ω_{n} = √2; 2ζω_{n} = 2 → ζ = 1/√2 = 0.707 → ==under damped== (roots −1 ± j1).", sec=S)
P("For the block diagram shown, the transfer function C(s)/R(s) equals",
  ["(s^{2} + 1)/s^{2}", "(s^{2} + s + 1)/s^{2}", "(s^{2} + s + 1)/s^{3}", "1/(s^{2} + s + 1)"], 1,
  "R feeds forward to both summers. First summer: R/s + R. After the second 1/s: R/s^{2} + R/s. Second summer adds R:\nC = R(1 + 1/s + 1/s^{2}) → C/R = ==(s^{2} + s + 1)/s^{2}==.", fig=(42, 212, 132, 682, 232), sec=S)
P("The transfer function of the given block diagram (1/G_{2} in front, then a summer with positive feedback from C, then G_{1} and G_{2}) is",
  ["C(s)/R(s) = G_{1}/(1 + G_{1}G_{2})", "C(s)/R(s) = G_{1}/(1 − G_{1}G_{2})", "C(s)/R(s) = G_{2}/(1 − G_{1}G_{2})", "C(s)/R(s) = G_{2}/(1 + G_{1}G_{2})"], 1,
  "Positive unity feedback around G_{1}G_{2}: loop part = G_{1}G_{2}/(1 − G_{1}G_{2}). Multiply by 1/G_{2}: ==C/R = G_{1}/(1 − G_{1}G_{2})==.\n• Negative feedback: G/(1 + GH); positive feedback: G/(1 − GH).", fig=(42, 178, 452, 702, 542), sec=S)
P("The characteristic polynomial and the poles of a system with the transfer function G(s) = 4(s + 2)/[(s + 3)(s + 4)] are",
  ["4s + 8 and −3 and −4", "s^{2} + 7s + 12 = 0 and −2, −3 and −4", "4s + 8 and −2", "s^{2} + 7s + 12 = 0 and −3 and −4"], 3,
  "Characteristic polynomial = denominator: (s + 3)(s + 4) = ==s^{2} + 7s + 12 = 0==; poles at ==−3 and −4==. The zero is at −2.", sec=S)

S = EMF
P("An emf will be induced in a conductor if",
  ["it is perpendicular to the magnetic field", "it is parallel to the magnetic flux", "it lies in any direction to the flux", "it is moving at right angles to the flux"], 3,
  "Motional emf e = Blv sin θ needs relative motion that cuts the flux: maximum when the conductor ==moves at right angles to the flux==; zero when it moves parallel to it.\n• Fleming's right-hand rule gives the direction (generator).", sec=S)
P("The Lorentz force (on a current-carrying conductor) in vector notation is",
  ["(I × B)L", "(I^{2} · B^{2})L", "√(I/B) · L", "L/√(I/B)"], 0,
  "==F = (I × B)L== = IL × B (magnitude BIL sin θ).\n• On a moving charge: F = q(E + v × B).", sec=S)
P("A circuit has 1000 turns enclosing a magnetic circuit of 20 cm^{2} section. With 4 A the flux density is 1.0 Wb/m^{2} and with 9 A it is 1.4 Wb/m^{2}. The mean value of the inductance between these current limits is",
  ["1600 H", "160 H", "16 H", "0.16 H"], 3,
  "Δφ = ΔB × A = 0.4 × 20 × 10^{−4} = 8 × 10^{−4} Wb; ΔI = 5 A.\nL = NΔφ/ΔI = 1000 × 8 × 10^{−4}/5 = ==0.16 H== (incremental inductance).", sec=S)
P("The coefficient of coupling for two coils having L_{1} = 2 H, L_{2} = 8 H and M = 3 H is",
  ["0.1875", "0.75", "1.333", "5.333"], 1,
  "k = M/√(L_{1}L_{2}) = 3/√16 = ==0.75==.\n• 0 ≤ k ≤ 1; k = 1 for perfect coupling.", sec=S)
P("Statement A: The current in a constant inductance system does not change instantaneously.\nStatement B: In a constant inductance system the flux linkage is conserved initially.",
  ["Statements A and B are true; Statement B is the correct explanation for A", "Statements A and B are true but B is not the correct explanation for A", "Statement A is true and B is false", "Statement A is false and B is true"], 0,
  "By the theorem of constant flux linkages, the flux linkage ψ = Li cannot change instantaneously (that would need infinite voltage, v = dψ/dt). With L constant, ψ fixed means i fixed. So ==both are true and B explains A==.\n(The copy ticks (C); the constant-flux-linkage theorem shows statement B is also true.)", sec=S)
P("∇ · (∇ × A) is equal to",
  ["1", "−1", "0", "∞"], 2,
  "The divergence of a curl is always ==0== (vector identity).\n• Also ∇ × (∇V) = 0.", sec=S)
P("A wedge is described by z = 0, 30° < φ < 60°. Which of the following is incorrect?",
  ["The wedge lies in the x–y plane", "It is infinitely long", "On the wedge, 0 < ρ < ∞", "A unit normal to the wedge is ±a_{z}"], 1,
  "z = 0 puts the wedge in the x–y plane with normal ±a_{z}, and ρ is unrestricted (0 < ρ < ∞). It is a flat sector of infinite radius, not an 'infinitely long' object, so ==(B) is the incorrect statement== (Sadiku's answer).", sec=S)
P("A potential field is given by V = 3x^{2}y − yz. Which of the following is NOT true?",
  ["At point (1, 0, −1), V and E vanish", "x^{2}y = 1 is an equipotential line on the xy plane", "The equipotential surface V = −8 passes through the point P(2, −1, 4)", "The electric field at P is 12a_{x} − 8a_{y} − a_{z} V/m"], 0,
  "At (1, 0, −1): V = 0, but E = −∇V = −[6xy a_{x} + (3x^{2} − z) a_{y} − y a_{z}] = −4a_{y} ≠ 0. So ==(A) is not true==.\nChecks: on z = 0, V = 3x^{2}y, so x^{2}y = 1 is equipotential; at P, V = −12 + 4 = −8; E(P) = 12a_{x} − 8a_{y} − a_{z}.", sec=S)

S = DP
P("The location of synchronisation points is decided by the",
  ["Physical layer", "Transport layer", "Session layer", "Presentation layer"], 2,
  "The ==session layer== manages dialogues and inserts synchronisation (check) points so a long transfer can resume from the last checkpoint after a failure.\n• Presentation: encryption, compression, translation.", sec=S)
P("A typical example of a TDM system is",
  ["Multiplexing of address and data lines in a microprocessor", "A local telephone system", "Broadcast Radio", "Broadcast TV"], 0,
  "In the 8085 the lines AD_{0}–AD_{7} carry the address in the first clock period (ALE high) and data later — ==time division multiplexing==.\n• Broadcast radio/TV use FDM.", sec=S)
P("In mesh topology, the relationship between one device and another is",
  ["Primary to peer", "Peer to Peer", "Peer to primary", "Primary to secondary"], 1,
  "Every device has a dedicated link to every other device; all are equals → ==peer to peer==.\n• Primary–secondary relationship: point-to-multipoint lines (e.g. polling).", sec=S)
P("In circuit switching, the path",
  ["to be followed depends on the length of the message", "up to the next intermediate node is allocated before transmission of the message begins", "up to the destination is allocated before transmission of the message begins", "Both (A) and (B)"], 2,
  "Circuit switching sets up a dedicated path ==all the way to the destination before data flows== (call setup → transfer → teardown), as in the telephone network.\n• Packet/message switching: store-and-forward, hop by hop.", sec=S)
P("The biggest disadvantage of PCM is",
  ["inability to handle analog signals", "the high error rate which its quantizing noise introduces", "incompatibility with TDM", "the requirement of larger bandwidth"], 3,
  "Each sample becomes n bits, so PCM needs n times the bandwidth of PAM: BW ≈ nf_{s}/2 — ==larger bandwidth== is its main drawback.\n• Advantages: noise immunity, regenerative repeaters, easy TDM, encryption.", sec=S)
P("Companding is used",
  ["to overcome quantization noise in PCM", "in PCM transmission, to allow amplitude limiting in the receiver", "to protect small signals in PCM from quantizing distortion", "to overcome impulse noise"], 2,
  "Compression at the transmitter + expansion at the receiver gives finer steps to weak signals, so ==small signals are protected from quantising distortion== and SQNR is nearly constant over the range.\n(The copy ticks (B); the standard answer is (C).)\n• Laws: μ-law (μ = 255, USA/Japan), A-law (A = 87.6, Europe/India).", sec=S)
P("Quantizing noise occurs in",
  ["TDM", "FDM", "PCM", "PWM"], 2,
  "Only ==PCM== (and DM) round the sample amplitude to fixed levels, causing quantising noise: step Δ, noise power Δ^{2}/12.\n• PAM, PWM, PPM are analog pulse methods without quantisation.", sec=S)
P("For an 8255A, the device select signals CS′, A_{1}, A_{0} are 0, 1, 0 respectively. The selected I/O port is",
  ["Port A", "Port B", "Port C", "8255A is not selected"], 2,
  "CS′ = 0 selects the chip. A_{1}A_{0}: 00 Port A, 01 Port B, ==10 Port C==, 11 control register.", sec=S)
P("The number of ports used in the expanded mode in the 8051 is",
  ["one", "two", "three", "four"], 3,
  "The paper's key is ==four==. With external memory, P0 becomes the multiplexed low address/data bus, P2 the high address bus and P3 supplies RD′, WR′ and other control signals, while P1 remains for I/O — so all four ports take part in the expanded system.", sec=S)
P("Which of the following statements are true for the 8085 microprocessor?\n(i) CMP and SUB instructions are the same\n(ii) The INR instruction does not affect the carry flag\n(iii) The XRA A instruction clears the accumulator and resets all flags except the parity flag",
  ["(i) only", "(i) and (ii)", "(ii) and (iii)", "(iii) only"], 2,
  "(i) False: CMP only sets flags; SUB also changes A.\n(ii) True: INR/DCR affect all flags except CY.\n(iii) XRA A makes A = 00H and clears CY and AC (P = 1 and Z = 1 are set) → taken as true in the key.\nAnswer: ==(ii) and (iii)==.", sec=S)
P("Match the type of instruction with the instruction (8085):\n(a) One byte (b) 2 byte (c) 3 byte\n1. MVI A, 32H 2. LDA 2050 3. ADD B",
  ["1 2 3", "3 2 1", "2 1 3", "3 1 2"], 3,
  "ADD B: 1 byte (3); MVI A, 32H: 2 bytes (1); LDA 2050: 3 bytes (2) → ==3 1 2==.\n• Opcode + 8-bit data = 2 bytes; opcode + 16-bit address = 3 bytes.", sec=S)
P("______ pin of the 8086 indicates the presence of the arithmetic co-processor in the 8086 microprocessor system.",
  ["READY", "DEN′", "BHE′", "TEST′"], 3,
  "The WAIT instruction makes the 8086 check the ==TEST′== pin, driven by the BUSY output of the 8087 co-processor, to synchronise with it.\n• BHE′: upper byte enable; DEN′: data enable for transceivers; READY: slow memory handshake.", sec=S)

S = PE
P("Stator voltage control for speed control of an induction motor is suitable for",
  ["fan and pump drives", "drive of a crane", "running it as a generator", "constant load drive"], 0,
  "T ∝ V^{2}, so reducing voltage gives a small speed range with high slip losses. It suits loads whose torque falls with speed (T ∝ N^{2}), i.e. ==fans and pumps==.\n• Implemented with an AC voltage controller (back-to-back SCRs/TRIAC).", sec=S)
P("The output voltage waveform of a 3φ square wave inverter contains",
  ["Only even harmonics", "Both odd and even harmonics", "Only odd harmonics", "Only triplen harmonics"], 2,
  "A quarter-wave symmetric waveform has ==only odd harmonics==; in the 3-phase line voltage the triplen ones also cancel, leaving 5th, 7th, 11th, 13th… (6k ± 1).", sec=S)
P("Consider the following statements about the Voltage Source Inverter (VSI):\n(i) A VSI has a stiff d.c. voltage source at its input terminals\n(ii) A VSI is one in which the d.c. source has small or negligible impedance\n(iii) VSIs are not suitable for multimotor drives\n(iv) In a VSI, a short circuit at its terminals causes the current to rise very fast",
  ["(i), (ii) and (iv) are correct", "(ii) and (iii) are correct", "(i) and (iii) are correct", "(iii) and (iv) are correct"], 0,
  "(i), (ii), (iv) are true; (iii) is false — VSIs are well suited to multi-motor drives. Answer: ==(i), (ii) and (iv)==.\n• CSI: stiff current source (large series inductor), inherent short-circuit protection.", sec=S)
P("A single phase voltage source square wave inverter feeds a pure inductive load. The waveform of the load current will be",
  ["Sinusoidal", "Rectangular", "Trapezoidal", "Triangular"], 3,
  "With a constant ±V across L, di/dt = ±V/L, so the current ramps up and down linearly → ==triangular==.\n• R–L load: exponential segments; pure R: square.", sec=S)
P("Match the converter topology with the ripple frequency of its output (f_{s} = supply frequency):\n(a) Three phase half controlled (b) Single phase half wave controlled (c) Three phase fully controlled (d) Single phase fully controlled\n1. 2f_{s} 2. 6f_{s} 3. 3f_{s} 4. f_{s}",
  ["1 2 4 3", "3 2 4 1", "3 4 2 1", "3 2 1 4"], 2,
  "Ripple frequency = pulse number × f_{s}: 3-φ half wave/semi (3-pulse) → 3f_{s}; 1-φ half wave → f_{s}; 3-φ full (6-pulse) → 6f_{s}; 1-φ full → 2f_{s}.\nAnswer: ==3 4 2 1==", sec=S)
P("The cooling time constant of a motor is usually",
  ["Less than the heating time constant", "Equal to the heating time constant", "More than the heating time constant", "Proportional to load"], 2,
  "When the motor stops, its fan stops too, so heat leaves more slowly: the ==cooling time constant is larger== (2–3 times) than the heating time constant.\n• Temperature rise θ = θ_{f}(1 − e^{−t/τ}).", sec=S)
P("The voltage blocking capability of an IGBT is determined by the",
  ["injection layer", "body layer", "metal used for contacts", "drift layer"], 3,
  "The lightly doped, wide n^{−} ==drift layer== supports the depletion region, so its thickness and doping set the blocking voltage.\n• The p^{+} injection layer provides conductivity modulation (low on-state drop).", sec=S)
P("The circuit turn-off time of an SCR is defined as the time",
  ["taken by the SCR to turn off", "required for the SCR current to become zero", "for which the SCR is reverse biased by the commutation circuit", "for reducing the current below the holding current"], 2,
  "Circuit turn-off time t_{c} = the time the ==commutation circuit keeps the SCR reverse biased==. For reliable commutation t_{c} > t_{q} (the device turn-off time).", sec=S)
P("The latching current of an SCR is 20 mA. Its holding current will be",
  ["23 mA", "40 mA", "10 mA", "60 mA"], 2,
  "Holding current is always less than latching current (typically I_{L} ≈ 2–3 I_{H}) → about ==10 mA==.", sec=S)
P("Choose the correct statement with respect to the given circuit (a single SCR feeding an R–L load with a freewheeling diode across the load).",
  ["The load voltage can never be negative", "The load voltage can never be positive", "The load voltage can never be zero", "The load current can be negative"], 0,
  "When the supply goes negative the freewheeling diode conducts and clamps the load voltage at ≈ 0, so ==the load voltage can never be negative== (V_{o} = (V_{m}/2π)(1 + cos α)). The load current also stays positive.\n• Without the diode the inductor would drive the output negative until the SCR turns off.", fig=(51, 268, 108, 582, 238), sec=S)

S = PS
P("The pressure of SF_{6} gas in a circuit breaker is around",
  ["0.25 kg/cm^{2}", "1 kg/cm^{2}", "4 kg/cm^{2}", "40 kg/cm^{2}"], 2,
  "Puffer-type SF_{6} breakers use gas at about ==3–5 kg/cm^{2} (≈ 4)==; two-pressure designs used ≈ 14–16 kg/cm^{2} in the high-pressure chamber.\n• SF_{6} is electronegative: dielectric strength about 2.5–3 times air.", sec=S)
P("For a single line to ground fault on phase a, the terminal conditions are",
  ["V_{a} = 0; I_{b} = I_{c} = 0", "V_{b} = 0; I_{a} = I_{c} = 0", "V_{c} = 0; I_{a} = I_{b} = 0", "V_{a} = 0; V_{b} = 0; I_{c} = 0"], 0,
  "Phase a shorted to ground: ==V_{a} = 0, I_{b} = I_{c} = 0==. This gives I_{a1} = I_{a2} = I_{a0} (the sequence networks in series) and I_{f} = 3E/(Z_{1} + Z_{2} + Z_{0}).\n• L–L fault (b–c): I_{a} = 0, I_{b} = −I_{c}, V_{b} = V_{c}.", sec=S)
P("If the fault current is 2000 A, the relay setting is 50% and the CT ratio is 400/5, the plug setting multiplier is",
  ["25", "15", "50", "10"], 3,
  "Relay current = 2000 × 5/400 = 25 A. Pick-up = 50 % of 5 A = 2.5 A.\nPSM = 25/2.5 = ==10==.\n• Operating time = TMS × time from the relay curve at this PSM.", sec=S)
P("Consider the following statements about the function of a booster in a distribution network:\n(1) A booster is a series dc generator connected in series with the feeder.\n(2) A booster is a series dc generator connected in parallel to the feeder.\n(3) Feeders can be regulated independently.\nWhich are correct?",
  ["1 and 2", "2 and 3", "1 and 3", "1 only"], 2,
  "A booster is a series generator ==in series== with the feeder; its emf rises with load current, compensating the feeder drop, so each feeder can be regulated independently → ==1 and 3==.", sec=S)
P("If the capacitance between two conductors of a 3 phase line is 4 μF, then the capacitance of each conductor to neutral is",
  ["4 μF", "8 μF", "12 μF", "0.25 μF"], 1,
  "Line-to-line capacitance is two line-to-neutral capacitances in series: C_{ab} = C_{n}/2 → C_{n} = 2 × 4 = ==8 μF==.\n• C_{n} = 2πε/ln(d/r) per metre.", sec=S)
P("The main drawback of the underground system over the overhead system in transmission and distribution of power is",
  ["exposure to lightning", "heavy initial cost", "exposure to smoke, ice, wind", "interference between power and communication lines"], 1,
  "Cables are ==very costly to lay== (and faults are hard to locate and repair). The other options are drawbacks of overhead lines that cables avoid.\n• Cables are used in cities, substations and river crossings.", sec=S)
P("Pin type insulators are generally not used for voltages exceeding",
  ["66 kV", "33 kV", "25 kV", "11 kV"], 1,
  "Above about ==33 kV== pin insulators become too big, heavy and costly; suspension (disc) insulators are used instead.\n• Strain insulators: dead ends and sharp turns; shackle: LT lines.", sec=S)
P("In a transmission/distribution system the feeder supplies power to the",
  ["transformer substations (step-up)", "service mains", "distributors", "feeders"], 2,
  "Feeder → ==distributors== → service mains → consumers. A feeder has no tappings, so it carries the same current along its length; distributors are tapped all along.", sec=S)
P("If the voltage magnitude V and phase angle δ are specified for a bus, the bus is classified as a",
  ["Slack bus", "Generator bus", "Load bus", "Feeder"], 0,
  "==Slack (swing) bus==: |V| and δ specified (δ = 0, reference); P and Q are calculated.\n• PV (generator) bus: P and |V| specified; PQ (load) bus: P and Q specified.", sec=S)
P("The number of units generated will be more if the ______ is more.",
  ["Cost factor", "Demand factor", "Depreciation factor", "Load factor"], 3,
  "Units generated = maximum demand × ==load factor== × 8760 h per year.\n• Load factor = average load/maximum demand.", sec=S)
P("In which of the following economic calculation methods is a fixed depreciation charge made every year and interest compounded on it annually?",
  ["Diminishing value method", "Linear value method", "Sinking fund method", "Straight line method"], 2,
  "In the ==sinking fund method== a fixed annual amount is set aside and earns compound interest, so that at the end of the plant's life it equals the replacement cost: q = P r/[(1 + r)^{n} − 1].\n• Straight line: equal annual charge, no interest.", sec=S)
P("A steam power station has an overall efficiency of 20% and 0.5 kg of coal is burnt per kWh of electrical energy generated. If the heat equivalent of 1 kWh is 860 kcal, the calorific value of the fuel is",
  ["860 kcal/kg", "86 kcal/kg", "8600 kcal/kg", "344 kcal/kg"], 2,
  "Heat input per kWh = 860/0.2 = 4300 kcal, supplied by 0.5 kg of coal → calorific value = 4300/0.5 = ==8600 kcal/kg==.", sec=S)

S = MI
P("A digital to analog converter can be considered as a",
  ["decoding device", "encoding device", "multiplexer", "summing amplifier"], 0,
  "A DAC converts a binary code back into an analog value, so it acts as a ==decoding device==; an ADC is an encoder.\n• Types: binary-weighted resistor, R–2R ladder (only two resistor values).", sec=S)
P("There are 100 turns in the moving coil of a moving coil instrument and the coil is wound on a 3 cm side square former. If the flux density in the air gap is 0.06 Wb/m^{2} and it carries a current of 12 mA, the deflecting torque on the coil is",
  ["21.6 × 10^{−6} N-m", "64.8 × 10^{−6} N-m", "32.4 × 10^{−6} N-m", "42.3 × 10^{−6} N-m"], 1,
  "T_{d} = NBIA = 100 × 0.06 × 12 × 10^{−3} × (0.03)^{2} = ==64.8 × 10^{−6} N-m==.\n• At balance T_{d} = Kθ, so θ ∝ I (uniform scale).", sec=S)
P("Thermocouples work on the",
  ["induction effect", "Seebeck effect", "piezo-electric effect", "magnetostrictive effect"], 1,
  "Two dissimilar metals with junctions at different temperatures produce an emf — the ==Seebeck effect==.\n• Peltier: heat absorbed/released at a junction carrying current; Thomson: in a single conductor with a temperature gradient.", sec=S)
P("Dummy strain gauges are used for",
  ["compensation of temperature changes", "increasing the sensitivity of the bridge in which they are included", "compensating for different expansion", "calibration of strain gauges"], 0,
  "A dummy gauge, mounted on the same material but not strained, sits in the adjacent bridge arm so that resistance changes due to ==temperature cancel out==.", sec=S)
P("The transducer that converts the measurand into the form of pulses is a ______ transducer.",
  ["digital", "active", "analog", "pulse"], 0,
  "A ==digital transducer== gives an output in discrete form — pulses or coded words (e.g. optical shaft encoders).\n• Analog transducers give a continuous output (LVDT, thermocouple).", sec=S)
P("In a spring-controlled moving iron instrument, the scale is",
  ["Uniform", "Cramped at the lower end and expanded at the upper end", "Expanded at the lower end and cramped at the upper end", "Cramped both at the lower and at the upper end"], 1,
  "Deflecting torque T_{d} = ½I^{2} dL/dθ ∝ I^{2}, and with spring control θ ∝ I^{2}, so the scale is ==cramped at the lower end and expanded at the upper end== (non-uniform).\n• MI meters read rms on AC and DC; PMMC has a uniform scale.", sec=S)
P("A dual beam CRO uses",
  ["an electronic switch", "two sets of VDPs and a single set of HDPs", "one electron gun", "two time base generator circuits"], 1,
  "A dual-beam CRO has two electron guns (two beams) with ==two sets of vertical deflection plates but a common set of horizontal plates== (one time base).\n• A dual-trace CRO has one beam and uses an electronic switch (chopped/alternate mode).", sec=S)
P("The bridge shown in the figure is balanced (arm AD: R_{1} = 1 kΩ in parallel with C = 0.5 μF; AB: R_{2} = 0.6 kΩ; DC: R_{4} = 0.4 kΩ; BC: R_{3} in series with L_{3}). The values of R_{3} and L_{3} will be",
  ["120 Ω, 0.12 H", "240 Ω, 0.12 H", "280 Ω, 0.129 H", "120 Ω, 0.24 H"], 1,
  "Maxwell's inductance–capacitance bridge: (R_{3} + jωL_{3}) = R_{2}R_{4}(1/R_{1} + jωC).\nR_{3} = R_{2}R_{4}/R_{1} = 600 × 400/1000 = 240 Ω; L_{3} = R_{2}R_{4}C = 600 × 400 × 0.5 × 10^{−6} = 0.12 H → ==240 Ω, 0.12 H==.", fig=(56, 285, 545, 575, 790), sec=S)
P("To measure precise inductance from a few μH to several henries, the ______ bridge is used.",
  ["Maxwell's", "Hay", "Maxwell-Wein", "Anderson"], 3,
  "The ==Anderson bridge== (a modified Maxwell bridge with an extra R and fixed C) measures inductance very accurately over a wide range, from a few μH to several H.\n• Hay: high-Q coils; Maxwell: medium-Q; Owen: wide range too; Schering: capacitance.", sec=S)
P("The material of wires used for making resistance standards is usually",
  ["Manganin", "Nichrome", "Copper", "Phosphor bronze"], 0,
  "==Manganin== (Cu–Mn–Ni) has a very low temperature coefficient and low thermo-emf against copper, so it is used for standard resistors and shunts.\n• Nichrome: heaters; phosphor bronze: control springs and suspensions.", sec=S)

S = EC
P("If v_{1} = 30 sin(ωt + 10°) V and v_{2} = 20 sin(ωt + 50°) V, which of these statements is true?",
  ["v_{1} leads v_{2}", "v_{2} leads v_{1}", "v_{1} and v_{2} are in phase with each other", "v_{1} and v_{2} are exactly out of phase with each other"], 1,
  "Phase of v_{2} (50°) is greater than that of v_{1} (10°): ==v_{2} leads v_{1} by 40°==. The amplitudes do not affect phase.", sec=S)
P("The input and output impedances of the two port network shown in the figure are respectively",
  ["4 Ω, 3 Ω", "4 Ω, 2 Ω", "3 Ω, 2 Ω", "2 Ω, 1 Ω"], 0,
  "π network: 8 Ω across port 1, 4 Ω series, 4 Ω across port 2.\nInput (port 2 open): 8 ∥ (4 + 4) = 4 Ω. Output (port 1 open): 4 ∥ (4 + 8) = 3 Ω → ==4 Ω, 3 Ω==.", fig=(58, 305, 150, 625, 325), sec=S)
P("The h-parameters h_{11} and h_{21} are obtained",
  ["by shorting the output terminals", "by opening the input terminals", "by shorting the input terminals", "by opening the output terminals"], 0,
  "h_{11} = V_{1}/I_{1} and h_{21} = I_{2}/I_{1} with ==V_{2} = 0 (output shorted)==.\n• h_{12} = V_{1}/V_{2} and h_{22} = I_{2}/V_{2} with I_{1} = 0 (input open).", sec=S)
P("The current in a 2 H inductor varies at a rate of 2 A/s (starting from zero). Find the energy stored in the magnetic field after 2 s.",
  ["4 J", "32 J", "16 J", "8 J"], 2,
  "i = 2t → i(2) = 4 A. W = ½Li^{2} = ½ × 2 × 16 = ==16 J==.\n• The induced voltage is constant: v = L di/dt = 4 V.", sec=S)
P("An RC circuit with R = 150 Ω and C = 2 μF is excited by a dc source of 15 V by closing the switch at t = 0. The initial and final voltages across the capacitor are respectively",
  ["10 V, 15 V", "15 V, 0 V", "0 V, 15 V", "0 V, 10 V"], 2,
  "An uncharged capacitor cannot change its voltage instantly: v_{C}(0^{+}) = 0; at steady state it charges to the supply: ==0 V, 15 V==. τ = RC = 300 μs.", sec=S)
P("Two series resonant filters are shown (filter 1: C_{1}, L_{1}, R; filter 2: C_{2} = 4C_{1}, L_{2} = L_{1}/4, R). If the 3-dB bandwidth of filter 1 is B_{1} and that of filter 2 is B_{2}, the value of B_{1}/B_{2} is",
  ["4", "1", "1/2", "1/4"], 3,
  "For a series RLC band-pass, B = R/L (rad/s). B_{1} = R/L_{1}; B_{2} = R/(L_{1}/4) = 4R/L_{1} → ==B_{1}/B_{2} = 1/4==. (Both have the same ω_{0}, since L_{2}C_{2} = L_{1}C_{1}.)", fig=(59, 90, 526, 762, 727), sec=S)
P("The Thevenin voltage (V_{Th}) and Thevenin resistance (R_{Th}) at terminals a and b in the circuit shown are",
  ["V_{Th} = 50 V, R_{Th} = 20 Ω", "V_{Th} = 40 V, R_{Th} = 4 Ω", "V_{Th} = 4 V, R_{Th} = 40 Ω", "V_{Th} = 50 V, R_{Th} = 5 Ω"], 1,
  "V_{Th} = 50 × 20/(5 + 20) = 40 V; R_{Th} = 5 ∥ 20 = 4 Ω → ==40 V, 4 Ω==.", fig=(60, 325, 125, 572, 262), sec=S)
P("The voltage V_{o} across the capacitor in the circuit (10∠0° V source, 1 Ω in series, capacitor −j1 Ω) is",
  ["5∠0° V", "7.071∠45° V", "7.071∠−45° V", "5∠−45° V"], 2,
  "V_{o} = 10 × (−j1)/(1 − j1) = 10 × (1∠−90°)/(√2∠−45°) = ==7.071∠−45° V==.", fig=(60, 325, 405, 562, 527), sec=S)
P("Find the voltage V_{o} of the circuit shown (j6 Ω, a 4∠90° A current source and −j3 Ω, all in parallel).",
  ["−24 V", "−8 V", "8 V", "24 V"], 3,
  "Y = 1/(j6) + 1/(−j3) = −j/6 + j/3 = j/6 S → Z = −j6 Ω.\nV_{o} = I Z = (j4)(−j6) = ==24 V==.", fig=(60, 298, 708, 600, 842), sec=S)
