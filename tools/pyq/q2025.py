# TNPSC CTSE (Non-Interview Posts) 2025 Paper II, EEE (Code 400), 10.08.2025 AN. P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")


S = DP
P("The minimum pass band magnitude of the Butterworth filter is",
  ["1/(1 + ε^{2})", "1/A^{2}", "1/√(1 − ε^{2})", "√(1 − ε^{2})"], 3,
  "Butterworth: |H(jΩ)|^{2} = 1/[1 + ε^{2}(Ω/Ω_{c})^{2N}]. At the pass-band edge the magnitude is 1/√(1 + ε^{2}).\nAs per the key, ==√(1 − ε^{2})== — for small ε this is practically the same value (both ≈ 1 − ε^{2}/2).", sec=S)
P("In type I Chebyshev filters, the magnitude characteristic is",
  ["monotonic in the pass band", "equiripple in the stop band", "equiripple in the pass band", "squared in the stop band"], 2,
  "Chebyshev I: ==equiripple in the pass band==, monotonic stop band. Chebyshev II (inverse): monotonic pass band, equiripple stop band. Butterworth: maximally flat, monotonic in both.", sec=S)
P("For the continuous time signal x(t) = sin 50πt, the fundamental period is",
  ["25 s", "1/25 s", "50 s", "1/50 s"], 1,
  "ω = 50π → T = 2π/ω = ==1/25 s== (f = 25 Hz).", sec=S)
P("An important feature of linear modulation schemes is that the",
  ["carrier merely translates the message signal", "carrier is completely different from the message signal", "carrier merely receives the message signal", "there is no change in the carrier signal"], 0,
  "In linear (amplitude) modulation — AM, DSB-SC, SSB, VSB — the carrier simply ==shifts (translates) the message spectrum== to ±f_{c}; the spectrum shape is kept. FM/PM are non-linear.", sec=S)
P("Digital tone detection can easily be performed by computing ______ of the DTMF signal.",
  ["FFT", "ZFT", "IDFT", "DFT"], 3,
  "DTMF detection needs only 8 frequency bins, so the ==DFT== at those bins (Goertzel algorithm) is computed — cheaper than a full FFT.", sec=S)
P("Write an 8085 ALP such that the final content of the accumulator is FF, without using any immediate addressing mode instruction.",
  ["MVI A, FF", "XRA A; DCR M", "XRA A; INR A", "XRA A; DCR A"], 3,
  "XRA A clears A (00H); ==DCR A== → 00 − 1 = FFH. MVI is immediate; DCR M changes memory, not A; INR A gives 01H.", sec=S)
P("The number of counters and the number of bits in each counter of the 8253 programmable timer are",
  ["3 and 16 bit counters", "3 and 8 bit counters", "4 and 16 bit counters", "4 and 8 bit counters"], 0,
  "8253/8254: ==three independent 16-bit down counters==, six modes (0–5), up to 2.6 MHz (8253) / 10 MHz (8254).", sec=S)
P("The basic steps of execution of an instruction are",
  ["fetch, execute, decode", "decode, fetch, execute", "execute, fetch, decode", "fetch, decode, execute"], 3,
  "Instruction cycle: ==fetch → decode → execute== (opcode fetch is always the first machine cycle).", sec=S)
P("The instruction set of the 8085 can be divided into ______ functional groups.",
  ["2", "4", "8", "3"], 1,
  "As per the key, ==4==. Note: Gaonkar lists five groups — data transfer, arithmetic, logical, branching and machine control; some books merge branching with machine control and count four. Five is not an option here.", sec=S)
P("The 8257 enables a designer to interface a maximum of ______ I/O devices.",
  ["8", "4", "16", "2"], 1,
  "8257 DMA controller has ==4 independent channels== (CH0–CH3), each with 16-bit address and 14-bit count registers.", sec=S)

S = PS
P("A Translay scheme is similar to the ______ balance system.",
  ["current", "voltage", "distance", "differential"], 1,
  "Translay (feeder) protection is a ==voltage balance== scheme using induction-type relays at each end with pilot wires.", sec=S)
P("In a 220 kV system, the inductance and capacitance up to the circuit breaker location are 25 mH and 0.025 μF respectively. The value of resistor required across the breaker contacts to give no transient oscillations is",
  ["25 Ω", "250 Ω", "500 Ω", "1000 Ω"], 2,
  "Critical damping resistance R = ½√(L/C) = 0.5√(0.025/0.025 × 10^{−6}) = 0.5 × 1000 = ==500 Ω==.", sec=S)
P("A salient pole alternator without dampers is rated 20 MVA, 13.8 kV and has X_{d}'' = j0.25 pu. The negative and zero sequence reactances are j0.35 and j0.1 pu respectively. The neutral is solidly grounded. Determine the symmetrical current components I_{a0}, I_{a1}, I_{a2} for LG and LL faults in per unit.",
  ["LG: 0, −j1.43, +j1.43; LL: 0, −j1.667, +j1.667", "LG: 0, 0, +j1.43; LL: 0, +j1.667, 0", "LG: −j1.43, −j1.43, −j1.43; LL: 0, −j1.667, +j1.667", "LG: −j1.43, 0, +j1.43; LL: 0, −j1.667, +j1.667"], 2,
  "LG: I_{a0} = I_{a1} = I_{a2} = 1/j(0.25 + 0.35 + 0.1) = ==−j1.43 pu== each (I_{f} = 3I_{a0} = −j4.29).\nLL: I_{a0} = 0, I_{a1} = 1/j(0.25 + 0.35) = ==−j1.667==, I_{a2} = −I_{a1} = +j1.667.", sec=S)
P("The three phase short circuit MVA to be interrupted by a circuit breaker in a power system is given by",
  ["√3 × post fault line voltage in kV × SC current in kA", "3 × pre fault line voltage in kV × SC current in kA", "√3 × pre fault line voltage in kV × SC current in kA", "(1/√3) × pre fault line voltage in kV × SC current in kA"], 2,
  "Breaking MVA = ==√3 × pre-fault (rated) line kV × SC kA==. (Post-fault voltage at the fault is nearly zero.)", sec=S)
P("In the Gauss-Seidel method of power flow, the number of iterations may be reduced if the correction in voltage at each bus is multiplied by",
  ["Gauss constant", "blocking factor", "deceleration factor", "acceleration factor"], 3,
  "V^{k+1} = V^{k} + α(V_{calc} − V^{k}) with ==acceleration factor α ≈ 1.4–1.6==.", sec=S)
P("If a combination of HRC fuse and circuit breaker is used, the circuit breaker operates for",
  ["low over load currents", "short circuit currents", "all abnormal currents", "the combination is never used in practice"], 0,
  "The CB (thermal/overload release) handles ==low overloads==; the HRC fuse, being faster at high currents, clears short circuits (backup protection).", sec=S)
P("______ is the phenomenon of current interruption before the natural current zero is reached.",
  ["RRRV", "capacitive current breaking", "current chopping", "resistance switching"], 2,
  "==Current chopping==: an over-efficient breaker (air-blast, vacuum) cuts small inductive (magnetising) currents before zero → high overvoltage ½Li^{2} = ½Cv^{2}. Cure: resistance switching.", sec=S)
P("The maximum power that can be transmitted without loss of stability is",
  ["P_{max} = (|E||V|/X) sin δ", "P_{max} = (|E||V|/X) cos δ", "P_{max} = |E||V|/X", "P_{max} = (|E||V|/X) sin 30°"], 2,
  "P = (EV/X) sin δ is maximum at δ = 90° → ==P_{max} = EV/X== (steady-state stability limit).", sec=S)
P("In bus bar protection, the method of providing an earthed metal barrier surrounding the bus bar throughout its entire length is called",
  ["distance protection", "time graded over current protection", "fault bus protection", "differential protection"], 2,
  "==Fault bus (frame leakage) protection==: an earthed metal enclosure makes every fault an earth fault, detected by a CT in the enclosure's earth connection.", sec=S)
P("In a 132 kV system, the line to ground capacitance is 0.01 μF and the inductance is 5 H. Determine the resistance to be used across the contacts to eliminate the restriking voltage.",
  ["16.29 kΩ", "8.92 kΩ", "11.18 kΩ", "18.77 kΩ"], 2,
  "R = ½√(L/C) = 0.5√(5/10^{−8}) = 0.5 × 22361 = ==11.18 kΩ==.", sec=S)
P("In load flow studies, the load bus is denoted as",
  ["a voltage dependent impedance at the bus", "constant voltage and real power", "constant real and reactive powers", "constant voltage and reactive power"], 2,
  "Load (PQ) bus: ==P and Q specified==, |V| and δ unknown. Generator (PV) bus: P and |V|. Slack: |V| and δ.", sec=S)
P("In a (percentage) differential relay, the restraining coil current is",
  ["the current in the operating coil", "the current flowing into the protected zone", "the difference between the current entering and leaving the protected zone", "the current in the primary winding of the CT"], 1,
  "The restraining coil sits in the circulating path and carries (I_{1} + I_{2})/2 — i.e. the ==through current flowing into (and out of) the protected zone==; the operating coil carries the difference I_{1} − I_{2}.\nNote: the copy's tick is on (D); the CT primary current is the line current itself, not what the relay coil carries, so (B) is the better answer.", sec=S)
P("Identify an over current relay with directional restraint from the following.",
  ["impedance relay", "mho relay", "reactance relay", "over current relay"], 2,
  "==Reactance relay==: overcurrent element with directional restraint; operates for X < set value (straight line parallel to R axis). Impedance: voltage-restrained overcurrent; mho: voltage-restrained directional.", sec=S)
P("Identify the option that does not contribute to the improvement of steady state stability.",
  ["increasing the system voltage", "decreasing the generator inertia", "reducing the transfer reactance", "using a series capacitor in the transmission lines"], 1,
  "P_{max} = EV/X depends on voltage and reactance only. Inertia does not affect the steady-state limit (and higher, not lower, inertia helps transient stability) → ==decreasing inertia== does not help.", sec=S)
P("The type of circuit breaker commonly used for high voltage and high power applications is",
  ["miniature circuit breaker (MCB)", "air circuit breaker (ACB)", "vacuum circuit breaker (VCB)", "SF_{6} circuit breaker"], 3,
  "==SF_{6}== breakers dominate 66 kV–765 kV. VCB: 3.3–33 kV; ACB/MCB: LV.", sec=S)
P("High frequency vibrations in overhead transmission lines are greatly diminished by",
  ["galloping rods", "Stockbridge damper", "Varney damper", "high inertia clamps"], 1,
  "Aeolian (high-frequency, low-amplitude) vibration is damped by ==Stockbridge dampers== (two weights on a messenger cable). Galloping (low frequency, large amplitude) needs other measures.", sec=S)
# Q27 skipped: same question as 2024 Paper III Q59.
P("The surge impedance of a 50 mile long underground cable is 50 Ω. For a 100 mile length of the same cable, the surge impedance will be",
  ["25 Ω", "100 Ω", "50 Ω", "0 Ω"], 2,
  "Z_{c} = √(L/C) uses per-unit-length values → ==independent of length: 50 Ω==.", sec=S)
P("Which of the following FACTS controllers would not provide series compensation?",
  ["Static Synchronous Series Compensator (SSSC)", "Interline Power Flow Controller (IPFC)", "Unified Power Flow Controller (UPFC)", "Static Compensator (STATCOM)"], 3,
  "==STATCOM is a shunt== controller (VSC in parallel). SSSC: series; IPFC: series-series; UPFC: series-shunt.", sec=S)
P("The load factor of nuclear power plants ranges from",
  ["20 to 30 %", "40 to 50 %", "65 to 75 %", "80 to 90 %"], 3,
  "Nuclear plants are base-load stations run continuously → high load factor ==80–90 %==.", sec=S)
P("A small generating plant of 1 MW capacity uses gas of calorific value 4000 kJ/m^{3}. If the overall efficiency of the plant is 40 %, the volume of gas required per hour at full load is",
  ["3,000 m^{3}/hr", "2,250 m^{3}/hr", "1,250 m^{3}/hr", "1,000 m^{3}/hr"], 1,
  "Heat input = 1000 kW/0.4 = 2500 kJ/s = 9 × 10^{6} kJ/h → gas = 9 × 10^{6}/4000 = ==2250 m^{3}/h==.", sec=S)
P("A single circuit 50 Hz, 3-phase transmission line has R = 0.2 Ω/km, L = 1.3 mH/km and C = 0.01 μF/km. The voltage at the receiving end is 132 kV. If the line is open at the receiving end, the incident voltage to neutral at the receiving end would be",
  ["19,050 V", "25,400 V", "38,100 V", "76,200 V"], 2,
  "At an open end the reflected wave equals the incident wave, so V_{R} = 2V_{inc}.\nV_{R}(phase) = 132/√3 = 76.2 kV → V_{inc} = ==38.1 kV==.", sec=S)
P("A cable has an inductance of 0.22 mH per km and a capacitance of 0.202 μF per km. The surge impedance of the cable is",
  ["28 Ω", "33 Ω", "42 Ω", "50 Ω"], 1,
  "Z_{c} = √(L/C) = √(0.22 × 10^{−3}/0.202 × 10^{−6}) = √1089 = ==33 Ω==. (Cables 30–60 Ω; overhead lines ≈ 400 Ω.)", sec=S)
P("Which of the following methods help in reducing the corona effect?",
  ["increasing conductor size", "increasing conductor spacing", "decreasing conductor size", "both (A) and (B)"], 3,
  "Disruptive voltage V_{d} = g_{0}m δ r ln(d/r) rises with r and d → ==larger conductors (or bundling) and wider spacing== reduce corona.", sec=S)
P("Pumped storage plants are mostly used as",
  ["high head plants", "run off river plants", "peak load plants", "base load plants"], 2,
  "Water is pumped up at off-peak (cheap) hours and released at peak → ==peak load plant== (overall efficiency ≈ 70–75 %).", sec=S)
P("A transmission line between two level supports has a conductor cross-sectional area of 2 cm^{2}. Calculate the tension experienced by the line with a safety factor of 4, if the breaking stress is 4000 kg/cm^{2}.",
  ["4000 kg", "2000 kg", "1600 kg", "8000 kg"], 1,
  "Breaking load = 4000 × 2 = 8000 kg → working tension = 8000/4 = ==2000 kg==.", sec=S)
P("The per unit impedance of a line is X pu. If the base voltage is tripled and the base MVA is doubled, the new per unit impedance is",
  ["X", "X/9", "2X/9", "9X"], 2,
  "Z_{pu} ∝ MVA_{b}/kV_{b}^{2} → X × 2/3^{2} = ==2X/9==.", sec=S)
P("Shunt compensation in an EHV line is used to improve",
  ["stability and fault level", "fault level", "voltage profile and stability", "stability"], 2,
  "Shunt reactors/capacitors/SVC/STATCOM control reactive power → ==voltage profile== and also stability (by supporting mid-point voltage).", sec=S)
P("A 3φ transmission line has its conductors arranged with horizontal spacing, 'd' being the distance between adjacent conductors. If these conductors are rearranged to form an equilateral triangle with sides equal to 'd', then the",
  ["capacitance and inductance will increase", "capacitance increases and inductance decreases", "capacitance and inductance remain the same", "capacitance decreases, inductance increases"], 1,
  "Horizontal (d, d, 2d): GMD = ∛(d·d·2d) = 1.26d. Equilateral: GMD = d (smaller).\nL ∝ ln(GMD/r') falls and C ∝ 1/ln(GMD/r) rises → ==capacitance increases, inductance decreases==.\nNote: the copy's tick is on (D), which is the reverse; (B) is correct.", sec=S)
P("A stringing chart is useful for",
  ["finding the sag in the conductor", "designing the tower", "designing the insulator string", "finding the distance between towers"], 0,
  "Stringing chart: curves of ==sag and tension vs temperature== — used when erecting (stringing) the conductor at the site temperature.", sec=S)

S = EC
P("Determine the average power delivered to the network having input voltage v = 100 sin(ωt + 40°) and current i = 20 sin(ωt + 70°).",
  ["500√3 W", "1000√3 W", "2000 W", "2000√3 W"], 0,
  "P = ½V_{m}I_{m} cos θ = ½ × 100 × 20 × cos 30° = 1000 × √3/2 = ==500√3 W== (866 W; current leads → capacitive).", sec=S)
P("If a load is purely resistive and the true power is 5 W, what is the apparent power?",
  ["10 VA", "20 VA", "50 VA", "5 VA"], 3,
  "Pure R: pf = 1 → S = P = ==5 VA==, Q = 0.", sec=S)
P("A 5 μF capacitor with an initial voltage of 4 V is connected to a parallel combination of 3 kΩ and 6 kΩ resistors. The expression for the current in the 6 kΩ resistor after the switch is closed at t = 0 is",
  ["6e^{−100t} mA", "0.125e^{−100t} mA", "4e^{−100t} mA", "0.67e^{−100t} mA"], 3,
  "R_{eq} = 3 ∥ 6 = 2 kΩ → τ = 2 k × 5 μ = 10 ms → v = 4e^{−100t} V.\ni_{6k} = v/6 k = ==0.67e^{−100t} mA==.", fig=(15, 300, 445, 640, 575), sec=S)
P("In a star-connected three-phase system, the relation between line and phase values is",
  ["V_{L} = V, I_{L} = √3 I", "V_{L} = √3 V, I_{L} = I", "V_{L} = V/√3, I_{L} = I", "V_{L} = V, I_{L} = I/√3"], 1,
  "Star: ==V_{L} = √3V_{ph}, I_{L} = I_{ph}== (line voltage leads phase voltage by 30°). Delta: V_{L} = V_{ph}, I_{L} = √3I_{ph}.", sec=S)
P("A series R-L-C circuit having R = 5 Ω, L = 400 H and C = 4 F is fed from a 400∠0° V supply. The voltage across the capacitor at resonance will be",
  ["800 V", "1000 V", "400 V", "200 V"], 0,
  "ω_{0} = 1/√(LC) = 1/40 rad/s → X_{C} = 1/(ω_{0}C) = 10 Ω. I = V/R = 80 A → V_{C} = 80 × 10 = ==800 V== (Q = 2).", sec=S)
P("Identify the unit step response of the series RL circuit shown (v is the voltage across L).",
  ["v = e^{−Rt/L}u(t); i = (1/R)(1 − e^{−Rt/L})u(t)", "v = (1 − e^{−Rt/L})u(t); i = (1/R)e^{−Rt/L}u(t)", "v = e^{−Lt/R}u(t); i = (1/R)(1 − e^{−Lt/R})u(t)", "v = −e^{Rt/L}u(t); i = (1/R)(1 + e^{−Rt/L})u(t)"], 0,
  "Unit step input: i rises to 1/R with τ = L/R → ==i = (1/R)(1 − e^{−Rt/L})==; v_{L} = L di/dt = ==e^{−Rt/L}== (whole step appears across L at t = 0⁺).", fig=(16, 340, 430, 575, 570), sec=S)
P("The y-parameters of a 2-port network are given by [y] = [4 −4; 4 −3]. Then",
  ["the network is symmetrical and reciprocal", "the network is non-symmetrical and reciprocal", "the network is symmetrical and non-reciprocal", "the network is non-symmetrical and non-reciprocal"], 3,
  "Reciprocal needs y_{12} = y_{21}: −4 ≠ 4 ✗. Symmetrical needs y_{11} = y_{22}: 4 ≠ −3 ✗ → ==non-symmetrical and non-reciprocal==.", sec=S)
P("A 230/2300 V, star/delta, 3 phase transformer is rated at 230 kVA. Its rated secondary current per phase is",
  ["11.11 A", "66.66 A", "33.33 A", "133.33 A"], 2,
  "Secondary delta: V_{ph} = V_{L} = 2300 V → I_{ph} = 230000/(3 × 2300) = ==33.33 A== (line current 57.7 A).", sec=S)
P("In a parallel RLC circuit, the total current under resonance will be",
  ["minimum", "increasing", "decreasing", "constant"], 0,
  "Parallel resonance: admittance minimum (Z maximum = R) → line current ==minimum==, in phase with V (rejector circuit).", sec=S)
P("The total instantaneous power supplied by a three phase AC supply to a balanced R-L load is",
  ["zero", "constant", "pulsating with zero average", "three times the real power"], 1,
  "Balanced 3φ: the pulsating terms cancel → p(t) = 3V_{ph}I_{ph} cos φ = ==constant== (smooth torque in 3φ machines).", sec=S)
P("In a series RLC circuit, the condition for a critically damped response is",
  ["R/2L = 1/LC", "R/2L = L/C", "R/2L = (1/LC)^{2}", "(R/2L)^{2} = 1/LC"], 3,
  "Roots s = −R/2L ± √[(R/2L)^{2} − 1/LC]; equal roots when ==(R/2L)^{2} = 1/LC== → R = 2√(L/C).", sec=S)
P("Calculate the active (real) power consumed by an electric load if the total (apparent) power is 400 VA at 0.5 power factor.",
  ["400 W", "300 W", "200 W", "500 W"], 2,
  "P = S cos φ = 400 × 0.5 = ==200 W==.", sec=S)
P("The Thevenin equivalent of a network is a ______ with an independent voltage source.",
  ["resistor in parallel", "R = 0", "resistor in series", "R = ∞"], 2,
  "Thevenin: V_{TH} ==in series with R_{TH}==. Norton: I_{N} in parallel with R_{N} (R_{N} = R_{TH}).", sec=S)
P("The ratio of the maximum value to the effective value of an alternating quantity is called the",
  ["dynamic factor", "form factor", "leakage factor", "peak factor"], 3,
  "==Peak (crest) factor== = V_{m}/V_{rms} = 1.414 for a sine. Form factor = V_{rms}/V_{avg} = 1.11.", sec=S)
P("A total current of 10 A flows into a circuit consisting of 2 Ω, 4 Ω, 10 Ω and 20 Ω resistances connected in parallel. The currents in the 2 Ω, 4 Ω, 10 Ω and 20 Ω resistances are respectively",
  ["5.5 A, 2.8 A, 1.1 A, 0.55 A", "2.8 A, 1.1 A, 0.55 A, 5.5 A", "1.1 A, 0.55 A, 5.5 A, 2.8 A", "0.55 A, 5.5 A, 2.8 A, 1.1 A"], 0,
  "G = 0.5 + 0.25 + 0.1 + 0.05 = 0.9 S → V = 10/0.9 = 11.11 V.\nCurrents = V/R: ==5.56, 2.78, 1.11, 0.56 A== (largest in the smallest R).", sec=S)
P("A super node is considered in nodal analysis when there is a ______ between two nodes.",
  ["dependent current source", "voltage source", "independent current source", "impedance"], 1,
  "A ==voltage source (dependent or independent) between two non-reference nodes== forms a supernode: KCL is written for the combined node plus the source constraint. (Current source in a shared branch of meshes → supermesh.)", sec=S)
P("Find the value of resistance to be connected at A–B so that maximum power is transferred from the source (100 V source, 4 Ω in each line to a node pair across which is 8 Ω, then 1 Ω to A).",
  ["9 Ω", "5 Ω", "1 Ω", "8 Ω"], 1,
  "R_{TH}: short the source → (4 + 4) ∥ 8 = 4 Ω, plus 1 Ω → ==5 Ω==. Maximum power when R_{L} = R_{TH}.\n• V_{TH} = 100 × 8/16 = 50 V → P_{max} = 50^{2}/(4 × 5) = 125 W.", fig=(20, 290, 222, 600, 392), sec=S)
P("5 Ω and 10 Ω resistors are connected in series across a 50 V D.C. source. Find the voltage across the 10 Ω resistor.",
  ["5 V", "33.3 V", "66.6 V", "16.7 V"], 1,
  "Voltage division: 50 × 10/15 = ==33.3 V==.", sec=S)
P("Find the voltage between A and B in the voltage divider network shown (100 V across 1 kΩ, 5 kΩ and 4 kΩ in series; A is between 1 kΩ and 5 kΩ, B at the bottom of 4 kΩ).",
  ["90 V", "100 V", "91 V", "80 V"], 0,
  "V_{AB} = 100 × (5 + 4)/(1 + 5 + 4) = ==90 V==.", fig=(21, 300, 228, 585, 410), sec=S)
P("Application of Norton's theorem to a suitable electric circuit simplifies it into",
  ["a voltage source and a resistance in parallel", "a voltage source and a resistance in series", "a current source and a resistance in parallel", "a current source and a resistance in series"], 2,
  "Norton: ==current source I_{N} in parallel with R_{N}==. Thevenin: voltage source in series with R_{TH}.", sec=S)
P("Nodal analysis can be applied for",
  ["planar networks", "non-planar networks", "both planar and non-planar networks", "neither planar nor non-planar networks"], 2,
  "Nodal analysis works for ==any network (planar or non-planar)==; mesh analysis needs a planar network.", sec=S)
P("Find the equivalent Thevenin impedance across terminals a and b of the circuit shown (20 A source; 21 Ω from the top node to a, 12 Ω from a to the bottom node; 50 Ω from the top node to b, 30 Ω from b to the bottom node).",
  ["23.36 Ω", "113 Ω", "26.38 Ω", "24.37 Ω"], 2,
  "Open the current source. From a and b: (21 + 50) Ω in series via the top node, (12 + 30) Ω via the bottom node, and these two paths are in parallel.\nR_{TH} = 71 ∥ 42 = 2982/113 = ==26.39 Ω==.", fig=(22, 285, 410, 600, 590), sec=S)
P("Identify the resistor across which the most voltage drop appears (all connected in series).",
  ["4.7 kΩ", "5.6 kΩ", "10 kΩ", "9 kΩ"], 2,
  "In series the current is common, so V = IR is largest across the ==largest resistor, 10 kΩ==. (In parallel all have the same voltage.)", sec=S)
P("In an electric circuit, when elements are ______ connected, the current will be the same.",
  ["parallel", "series", "open", "short"], 1,
  "==Series==: same current, voltages add. Parallel: same voltage, currents add.", sec=S)
P("The current I_{SC} through the short circuit in the circuit shown (24 V source with 3 Ω and 1 Ω in its two lines, feeding 4 Ω, 2 Ω, 5 Ω in parallel and the short) is",
  ["8 A", "6 A", "4 A", "1 A"], 1,
  "The short bypasses the 4, 2 and 5 Ω resistors. I_{SC} = 24/(3 + 1) = ==6 A==.", fig=(23, 255, 382, 625, 530), sec=S)

S = EMF
P("Maxwell's first equation is described as the",
  ["differential form of Gauss's law", "integral form of Gauss's law", "differential form of Coulomb's law", "integral form of Coulomb's law"], 0,
  "∇·D = ρ_{v}: ==Gauss's law in differential (point) form==. Others: ∇·B = 0, ∇ × E = −∂B/∂t, ∇ × H = J + ∂D/∂t.", sec=S)
P("The unit of magnetic flux density is",
  ["Wb/m^{2}", "Wb/m^{3}", "Wb m^{3}", "Wb m^{2}"], 0,
  "B in ==Wb/m^{2} = tesla==. H in A/m; φ in Wb.", sec=S)
P("An inductor opposes the change in",
  ["magnetic flux", "current", "both (A) and (B)", "voltage"], 1,
  "v = L di/dt — an inductor opposes ==change of current== (a capacitor opposes change of voltage).", sec=S)
P("The equivalent self-inductance of two coils connected in series (no mutual coupling) is",
  ["L_{1} + L_{2}", "1/(L_{1} + L_{2})", "1/L_{1} + 1/L_{2}", "(L_{1} + L_{2})/(L_{1}L_{2})"], 0,
  "Series (uncoupled): ==L_{1} + L_{2}==. With mutual M: L_{1} + L_{2} ± 2M. Parallel uncoupled: L_{1}L_{2}/(L_{1} + L_{2}).", sec=S)
P("The magnetic flux linked with a coil in weber is given by φ = 6t^{2} + 3t + 2. The magnitude of the induced emf in the coil at t = 3 s will be",
  ["39 V", "44 V", "36 V", "50 V"], 0,
  "e = dφ/dt = 12t + 3 = 36 + 3 = ==39 V== (single turn).", sec=S)
P("The relation between magnetization M and magnetic field intensity H is",
  ["M = (1 + χ_{m})H", "M = χ_{m}H", "M = (1 − χ_{m})H", "M = μ_{0}(1 + χ_{m})H"], 1,
  "==M = χ_{m}H==; B = μ_{0}(H + M) = μ_{0}(1 + χ_{m})H = μ_{0}μ_{r}H.", sec=S)
P("The magnetomotive force around a closed path is equal to the",
  ["conduction current", "conduction and displacement current", "displacement current", "magnetic field intensity"], 1,
  "∮H·dl = ∫(J + ∂D/∂t)·dS = ==conduction + displacement current== enclosed (Ampere–Maxwell).", sec=S)
P("Two coils, a primary of 600 turns and a secondary of 30 turns, are wound on an iron ring of mean radius 0.1 m and cross-section 4 × 10^{−2} m diameter. Find their mutual inductance (μ_{r} for iron = 800).",
  ["3.15 × 10^{−2} H", "3.25 × 10^{−2} H", "3.45 × 10^{−2} H", "3.65 × 10^{−2} H"], 3,
  "A = π(0.02)^{2} = 1.257 × 10^{−3} m^{2}, l = 2π × 0.1 = 0.628 m.\nM = μ_{0}μ_{r}N_{1}N_{2}A/l = 4π × 10^{−7} × 800 × 600 × 30 × 1.257 × 10^{−3}/0.628 = 3.62 × 10^{−2} H → nearest ==3.65 × 10^{−2} H==.\nNote: the copy's tick is on 3.45 × 10^{−2} H, but the calculation gives 3.62 × 10^{−2} H.", sec=S)
P("A very long solenoid with 2 × 2 cm cross section has an iron core (μ_{r} = 1000) and 4000 turns per metre. The self inductance per metre will be",
  ["8.042 mH/m", "8.425 H/m", "8.042 H/m", "8.525 H/m"], 2,
  "L/l = μ_{0}μ_{r}n^{2}A = 4π × 10^{−7} × 1000 × (4000)^{2} × 4 × 10^{−4} = ==8.042 H/m==.", sec=S)
P("The Lorentz force equation is",
  ["F = QE", "F = Q(E − u × B)", "F = Q(E + u × B)", "F = Qu × B"], 2,
  "==F = Q(E + u × B)==: electric part QE plus magnetic part Qu × B (perpendicular to velocity, does no work).", sec=S)
P("The electric field strength of a (point) charge, with reference to distance,",
  ["increases", "decreases", "decreases with the square of distance", "increases with the square of distance"], 2,
  "E = Q/(4πε_{0}r^{2}) → ==inverse square==. Potential V ∝ 1/r.", sec=S)
# Q77 skipped: same question as 2024 Paper II Q88.
P("The energy stored in a capacitor is",
  ["½CV^{2}", "1/(2CV^{2})", "½(CV)^{2}", "1/[2(CV)^{2}]"], 0,
  "W = ==½CV^{2}== = Q^{2}/2C = ½QV. Inductor: ½LI^{2}.", sec=S)
P("The work done in moving a positive charge on an equipotential surface is",
  ["finite and positive", "finite and negative", "infinite", "zero"], 3,
  "W = Q(V_{B} − V_{A}) = ==0== since V is the same everywhere on the surface (E is normal to it).", sec=S)
P("The potential at point P(−4, 5, 6) in the potential field V = 2x^{2}z − 6y is",
  ["−66 V", "−162 V", "+66 V", "+162 V"], 3,
  "V = 2 × 16 × 6 − 6 × 5 = 192 − 30 = ==162 V==.", sec=S)
P("In the application of Gauss's law, if D is tangential to the surface, D·dS is",
  ["infinite", "D·4πr^{2}", "D·2πρl", "zero"], 3,
  "dS is normal to the surface; D tangential → angle 90° → ==D·dS = 0== (e.g. the end caps of a cylinder around a line charge).", sec=S)
P("If D = −48.2xy a_{x} + 16.24x^{2} a_{y} + 24.6 a_{z} pC/m^{2}, the volume charge density ρ_{v} will be",
  ["−3.2y pC/m^{3}", "−24.6x pC/m^{3}", "−16.24x^{2} pC/m^{3}", "−48.2y pC/m^{3}"], 3,
  "ρ_{v} = ∇·D = ∂(−48.2xy)/∂x + ∂(16.24x^{2})/∂y + ∂(24.6)/∂z = ==−48.2y pC/m^{3}==.", sec=S)
P("The boundary conditions for a conductor–free space boundary in electrostatics state that the",
  ["static electric field intensity inside a conductor is infinite", "static electric field intensity outside a conductor is zero", "static electric field intensity is zero everywhere", "static electric field intensity inside a conductor is zero"], 3,
  "Charges move to the surface until ==E = 0 inside the conductor==; just outside, E is normal: E_{t} = 0, D_{n} = ρ_{s}.", sec=S)
P("For any electrostatic field to be conservative, it must satisfy",
  ["∇·E = 0", "∮E·dl = ρ", "∇ × E = 0", "∇·E = Q"], 2,
  "Conservative (irrotational): ==∇ × E = 0==, equivalently ∮E·dl = 0, so E = −∇V.", sec=S)
P("Two capacitors C_{1} = 1 μF and C_{2} = 2 μF are connected in parallel across a 100 V dc supply. The charges on the capacitors are",
  ["Q_{1} = 100 μC and Q_{2} = 200 μC", "Q_{1} = 200 μC and Q_{2} = 100 μC", "Q_{1} = 100 μC and Q_{2} = 50 μC", "Q_{1} = 50 μC and Q_{2} = 100 μC"], 0,
  "Parallel: same V. Q = CV → ==100 μC and 200 μC==. (In series both would carry the same charge.)", sec=S)

S = CS
P("The Nyquist plot (system I) and the Bode magnitude plot (system II) of two systems are given. Then",
  ["both systems are type 0", "both systems are type 1", "system I is type 0 and system II is type 1", "system II is type 0 and system I is type 1"], 2,
  "System I: the Nyquist plot starts at a finite point on the real axis at ω = 0 → ==type 0==.\nSystem II: the Bode plot starts with a −20 dB/decade slope → one pole at origin → ==type 1==.", fig=(29, 210, 235, 670, 390), sec=S)
P("In the following properties of the Jordan canonical form, determine the false one.\n(a) Elements of the main diagonal are the eigenvalues\n(b) All the elements below the main diagonal are zero\n(c) Number of Jordan blocks = number of independent eigenvectors\n(d) There is more than one linearly independent eigenvector associated with each Jordan block",
  ["(a)", "(b)", "(c)", "(d)"], 3,
  "Each Jordan block has ==only one== independent eigenvector (the 1s on the super-diagonal show the missing ones) → (d) is false.", sec=S)
P("Compute the solution of the non-homogeneous state equation ẋ = [0 1; 0 −2]x + [0; 1]u, where u is a unit step, with x(0) = [1; 0].",
  ["[1; 0]", "[3/4 + t/2 + ¼e^{−2t}; ½(1 − e^{−2t})]", "[−1/4 + t/2 + ¼e^{−2t}; ½(1 − e^{−2t})]", "[i]"], 1,
  "ẋ_{2} = −2x_{2} + 1, x_{2}(0) = 0 → x_{2} = ½(1 − e^{−2t}).\nx_{1} = 1 + ∫x_{2} dt = 1 + t/2 − ¼(1 − e^{−2t}) = ==3/4 + t/2 + ¼e^{−2t}==. (Check t = 0: x_{1} = 1 ✓.)", sec=S)
P("Consider the plant with A = [0 1; −2 −3]. Determine for which B and C matrices it is both controllable and observable.",
  ["B = [−2; −2], C = [−2 −2]", "B = [−2; 2], C = [−2 0]", "B = [−2; −2], C = [−2 0]", "B = [−2; 2], C = [−2 −1]"], 2,
  "B = [−2; −2]: AB = [−2; 10] → det[B AB] = −20 − 4 = −24 ≠ 0 → controllable. (B = [−2; 2] gives AB = [2; −2], det = 0 ✗.)\nC = [−2 0]: CA = [0 −2] → det = 4 ≠ 0 → observable. (C = [−2 −2] gives CA = [4 4], det = 0 ✗.)\n→ ==B = [−2; −2], C = [−2 0]==.", sec=S)
P("The transfer function G(s) = C(sI − A)^{−1}B of the system ẋ = Ax + Bu, y = Cx + Du has a pole-zero cancellation. The system is",
  ["uncontrollable and unobservable", "observable and uncontrollable", "controllable and unobservable", "may be either (A) or (B) or (C)"], 3,
  "A pole-zero cancellation means the system is ==not completely controllable, or not completely observable, or neither== — the TF alone cannot say which.", sec=S)
P("The number of root locus branches terminating at infinity for the open loop transfer function G(s) = k(s + a)/[s(s^{2} + 4s + 12)] is",
  ["1", "2", "3", "4"], 1,
  "P = 3 poles, Z = 1 zero → P − Z = ==2 branches go to infinity== along asymptotes at ±90°.", sec=S)
P("The proportional integral (PI) controller has the effect of",
  ["decreased type of the system, reduced steady state error", "increased type of the system, reduced steady state error", "reduced type of the system, increased steady state error", "increased type and steady state error"], 1,
  "PI adds a pole at the origin → ==type increases by one, steady-state error reduces== (but relative stability worsens). PD improves transient response.", sec=S)
P("Determine the output voltage e_{o} for the configuration shown (op-amp differentiator: 2 mF input capacitor, 10 kΩ feedback resistor, input 1 V).",
  ["+20 V", "+5 V", "−5 V", "−20 V"], 3,
  "Differentiator: e_{o} = −RC de_{i}/dt, RC = 10 k × 2 m = 20 s.\nAs per the key, the input is taken to change at 1 V/s → e_{o} = ==−20 V==. (For a truly constant 1 V dc input the ideal output would be zero.)", fig=(32, 300, 205, 600, 345), sec=S)
P("The loop transfer function of a system is G(s)H(s) = k(s + 10)^{2}(s + 100)/[s(s + 25)]. The number of loci terminating at infinity is",
  ["0", "1", "2", "3"], 0,
  "P = 2 poles, Z = 3 zeros → 3 branches. Two start at the poles and ONE STARTS at infinity; all three end on the zeros.\nSo ==no branch terminates at infinity== (|P − Z| = 1 branch comes FROM infinity).\nNote: the copy's tick is on 1, which counts the branch that starts at infinity.", sec=S)
P("______ is the range of damping ratio desirable from relative stability and speed of response considerations.",
  ["0.4 to 0.7", "0.6 to 0.9", "0.5 to 0.8", "0.2 to 0.4"], 2,
  "As per the key, ==0.5 to 0.8==. Different books quote 0.4–0.7 or 0.4–0.8 (overshoot about 25 % down to 1.5 %); ζ ≈ 0.707 is the usual optimum.", sec=S)
P("If the characteristic equation of a system is s^{3} + 14s^{2} + 56s + k = 0, it will be stable only for",
  ["0 < k < 784", "10 > k < 660", "1 < k < 64", "4 < k < 784"], 0,
  "Routh: s^{1} row (14 × 56 − k)/14 > 0 → k < 784; s^{0}: k > 0 → ==0 < k < 784== (at k = 784, ω = √56 rad/s).", sec=S)
P("A (unity feedback) system with G(s) = 10/(1 + s) has a steady state error to a step input of",
  ["0", "1/11", "10", "∞"], 1,
  "Type 0: K_{p} = G(0) = 10 → e_{ss} = 1/(1 + K_{p}) = ==1/11==.", sec=S)
P("How many combinations of two non-touching loops are there in the given signal flow graph?",
  ["3", "2", "4", "5"], 1,
  "Two loops are non-touching if they share no node. List every loop, then check each pair for a common node.\nAs per the key, the graph has ==2== such pairs (the self loop with the small inner loop being one of them).", fig=(33, 255, 670, 640, 832), sec=S)
P("If the unit step response of a system is a unit impulse function, the transfer function of the system is",
  ["1", "1/s", "s", "1/s^{2}"], 2,
  "C(s) = 1, R(s) = 1/s → G(s) = C/R = ==s== (an ideal differentiator).", sec=S)
# Q100 skipped: same question as 2022 Q128.
S = RE
P("Large quantities of electrical energy can be stored using",
  ["pumped hydro", "batteries", "fly wheels", "SMES"], 0,
  "==Pumped hydro== is by far the largest grid storage (GWh scale, > 90 % of world storage). Batteries/flywheels/SMES are smaller or short-duration.", sec=S)
P("For a wind speed of 10 m/s and air density 1.226 kg/m^{3}, the maximum power density is",
  ["12.26 W/m^{2}", "363 W/m^{2}", "245.2 W/m^{2}", "613 W/m^{2}"], 3,
  "Power density in the wind = ½ρV^{3} = 0.5 × 1.226 × 1000 = ==613 W/m^{2}== (key).\n• Maximum extractable (Betz, 16/27): 0.593 × 613 = 363 W/m^{2}.", sec=S)
P("The reverse reaction of electrolysis of water is called the",
  ["fuel cell process", "thermodynamic process", "chemical polarization", "electrical process"], 0,
  "Electrolysis: 2H_{2}O + electricity → 2H_{2} + O_{2}. The reverse, 2H_{2} + O_{2} → 2H_{2}O + electricity + heat, is the ==fuel cell process==.", sec=S)
P("Assertion [A]: Wind turbines using aerodynamic lift produce more energy for a given swept area than wind turbines using aerodynamic drag.\nReason [R]: Lift produces more torque.",
  ["[A] is true but [R] is false", "Both [A] and [R] are true and [R] is the correct explanation of [A]", "[A] is false but [R] is true", "Both [A] and [R] are false"], 1,
  "As per the key, ==both true and R explains A==. Lift-type blades (HAWT, Darrieus) reach C_{p} ≈ 0.4–0.5 at high tip-speed ratio; drag-type (Savonius, cup) only ≈ 0.15–0.2 — they give high starting torque but little power.", sec=S)
P("The basic combination of gases used in a fuel cell is ______ and ______.",
  ["oxygen and nitrogen", "hydrogen and oxygen", "hydrogen and nitrogen", "oxygen and methane"], 1,
  "==Hydrogen (fuel, at anode) and oxygen (oxidant, at cathode)==; product water, ideal cell voltage ≈ 1.23 V.", sec=S)
P("The actual efficiency of a wind mill is about",
  ["35 %", "50 %", "40 %", "80 %"], 0,
  "Betz limit 59.3 %; practical turbines ≈ ==30–40 %== (key 35 %).", sec=S)
P("Assertion [A]: Smart grids are necessary for existing grids.\nReason [R]: To accept power injections from all distributed renewable sources, to enhance the economy and efficiency of operating electric power networks.",
  ["[A] is true but [R] is false", "Both [A] and [R] are true and [R] is the correct explanation of [A]", "[A] is false but [R] is true", "Both [A] and [R] are true, but [R] is not the correct explanation"], 1,
  "Smart grid = two-way power and data flow; it lets the grid ==absorb distributed renewables and run more economically== — R explains A.", sec=S)
P("Which concept is commonly used in demand-side management of the power system?",
  ["grid to vehicle (G2V)", "vehicle to grid (V2G)", "vehicle to home (V2H)", "grid to home (G2H)"], 1,
  "==V2G==: parked EV batteries feed power back at peak hours and charge off-peak — peak shaving/valley filling for DSM.", sec=S)
P("Among the following acids, which is used as the electrolyte in a fuel cell?",
  ["phosphoric acid", "sulfuric acid", "carbonic acid", "hydrofluoric acid"], 0,
  "==Phosphoric acid fuel cell (PAFC)==, ≈ 200 °C. Others: PEM (polymer), AFC (KOH), MCFC (molten carbonate), SOFC (zirconia).", sec=S)
P("Batteries used in hybrid, plug-in and electric vehicles are",
  ["primary batteries", "secondary batteries", "both primary and secondary batteries", "tertiary batteries"], 1,
  "EVs need rechargeable ==secondary batteries== (Li-ion, NiMH, lead-acid). Primary cells cannot be recharged.", sec=S)
P("A wind turbine generator works on the principle of",
  ["rotation", "momentum", "gravitation", "collision"], 1,
  "The rotor extracts energy by reducing the ==momentum== (and kinetic energy) of the air stream — actuator-disc momentum theory gives the Betz limit.", sec=S)
P("The integration issues of a wind unit with the grid include",
  ["reactive power supply", "voltage regulation", "frequency control", "all of the above"], 3,
  "Grid integration challenges: ==reactive power, voltage regulation/flicker, frequency control==, harmonics, fault ride-through, intermittency.", sec=S)
P("Identify the statement that best describes the process by which a pyrheliometer measures solar radiation.",
  ["Sunlight – window in pyrheliometer – thermopile – heat is converted into electrical signal – recorded", "Sunlight – window in pyrheliometer – heat is converted to electrical signal – thermopile – recorded", "Window in pyrheliometer – sunlight – thermopile – heat is converted into electrical signal – recorded", "Sunlight – heat is converted to electrical signal – window in pyrheliometer – thermopile – recorded"], 0,
  "Beam radiation enters the ==collimating window → falls on a thermopile → heating gives an emf → recorded==. Pyrheliometer measures direct (beam) radiation at normal incidence.", sec=S)
P("As the temperature of a solar cell decreases, how do the current and the voltage change?",
  ["current decreases and voltage increases", "current increases and voltage increases", "current decreases and voltage decreases", "current increases and voltage decreases"], 0,
  "Cooler cell: V_{oc} ==rises (≈ +2.3 mV/°C per Si cell)==, I_{sc} falls slightly (band gap widens) — overall power and efficiency improve.", sec=S)
P("In the solar PV system incremental conductance (INC) MPP tracking flow chart shown, identify the missing blocks (left to right).",
  ["Decrease I_{ref}, increase I_{ref}, decrease I_{ref}, increase I_{ref}", "Decrease V_{ref}, increase V_{ref}, decrease V_{ref}, increase V_{ref}", "Increase V_{ref}, decrease V_{ref}, decrease I_{ref}, increase I_{ref}", "Decrease V_{ref}, decrease I_{ref}, decrease V_{ref}, increase I_{ref}"], 1,
  "INC rule: at MPP dP/dV = 0, i.e. ΔI/ΔV = −I/V. The controller only moves V_{ref}: raise it when dP/dV > 0 (left of MPP), lower it when dP/dV < 0; when ΔV = 0, raise V_{ref} if ΔI > 0 and lower it if ΔI < 0.\nAs per the key, ==all four blocks adjust V_{ref} (decrease / increase / decrease / increase)==. Only option B keeps every block on V_{ref}.", fig=(39, 265, 222, 625, 548), sec=S)
P("Assertion [A]: An MPPT device is used in solar PV in order to extract maximum power from the solar PV throughout the day.\nReason [R]: An MPPT device tries to match the impedance of the module with that of the load/battery.",
  ["[A] is true but [R] is false", "Both [A] and [R] are true and [R] is the correct explanation of [A]", "[A] is false, [R] is true", "Both [A] and [R] are true but [R] is not the correct explanation of [A]"], 1,
  "Maximum power transfer occurs when the load seen by the module equals V_{mp}/I_{mp}; the MPPT dc-dc converter ==adjusts its duty ratio to match this impedance== as irradiance and temperature change.", sec=S)
P("The ministry for development, demonstration and utilization of renewable energy technologies in India is the",
  ["Ministry of New and Renewable Energy", "Ministry of Nominal and Renewable Sources", "Ministry of Conventional and Non-conventional Energy", "Ministry of Numerical and Renewable Energy"], 0,
  "==MNRE== (formerly Ministry of Non-Conventional Energy Sources, renamed 2006).", sec=S)
P("The solar energy received per square metre in India varies in the range ______ per day.",
  ["2 kWh to 4 kWh", "4 kWh to 7.5 kWh", "7.5 kWh to 9 kWh", "9 kWh to 12 kWh"], 1,
  "India: ==4–7 kWh/m^{2}/day== (key 4–7.5), with about 250–300 clear days a year.", sec=S)
P("Which type of solar cell provides the highest efficiency?",
  ["mono crystalline", "thin film technology", "poly crystalline", "amorphous solar cells"], 0,
  "Commercial efficiencies: ==mono-Si ≈ 18–22 %== > poly-Si 15–18 % > thin film (CdTe, CIGS) 10–15 % > amorphous Si 6–9 %.", sec=S)
P("The earth reflects back nearly ______ of the total solar radiant energy to space by reflection and scattering.",
  ["20 %", "10 %", "30 %", "50 %"], 2,
  "Earth's albedo ≈ ==30 %== (clouds, air, surface).", sec=S)
P("Global warming would lead to",
  ["increase of agriculture production", "acid rains", "change of climate pattern and its severity", "increase in the efficiency of heat engines"], 2,
  "Global warming → ==changes in climate patterns and more severe extremes== (heat waves, floods, sea-level rise). Acid rain is due to SO_{2}/NO_{x}, not warming.", sec=S)
P("______ made the first measurement of the spectral distribution from the sun.",
  ["Samuel Langley", "Samuel Kennedy", "Albert Einstein", "Alexander Graham Bell"], 0,
  "==Samuel P. Langley== (1880s) invented the bolometer and measured the solar spectrum, including the infrared.", sec=S)
P("Which law states that the total energy radiated per unit surface area per unit time is directly proportional to the fourth power of the black body's temperature?",
  ["Stefan–Boltzmann law", "Ampere's law", "Faraday's law", "Fleming's rules"], 0,
  "==Stefan–Boltzmann==: E = σT^{4}, σ = 5.67 × 10^{−8} W/m^{2}K^{4}. Wien: λ_{max}T = 2898 μm K.", sec=S)
P("The diffuse radiation which is scattered by atmospheric particles",
  ["has no unique direction", "has a unique direction", "has short wavelength compared to beam radiation", "has larger magnitude compared to beam radiation"], 0,
  "Diffuse (sky) radiation arrives from all over the sky — ==no unique direction==, so it cannot be focused. Beam radiation has a definite direction. Global = beam + diffuse.", sec=S)
P("Photovoltaic cells have mostly been made of",
  ["silicon", "carbon", "gallium", "cadmium"], 0,
  "Over 90 % of PV cells are ==silicon== (mono/poly/amorphous). GaAs and CdTe are used in special cells.", sec=S)

S = AD
P("Which among the following is true with respect to a PROM?",
  ["AND array is fixed and OR array is programmable", "both the AND array and OR array are programmable", "AND array is programmable and OR array is fixed", "both the AND and OR arrays are fixed"], 0,
  "PROM: ==fixed AND (full decoder), programmable OR==. PLA: both programmable. PAL: programmable AND, fixed OR.", sec=S)
P("CMOS circuits are extensively used for on-chip computers mainly because of their",
  ["high packing density", "high noise immunity", "low power dissipation", "low cost"], 0,
  "As per the key, ==high packing density==. The two go together: CMOS's extremely low static power is what allows millions of gates to be packed on one chip without overheating.", sec=S)
P("The toggle mode for a J-K flip flop is",
  ["J = 0, K = 0", "J = 1, K = 0", "J = 0, K = 1", "J = 1, K = 1"], 3,
  "JK: 00 hold, 01 reset, 10 set, ==11 toggle==.", sec=S)
P("A counter has 14 stable states, 0000 through 1101. If the input frequency is 50 kHz, what will be its output frequency?",
  ["3.57 kHz", "4 kHz", "2.8 kHz", "4.5 kHz"], 0,
  "Mod-14 counter: f_{out} = 50/14 = ==3.57 kHz==.", sec=S)
P("The resolution of a 4 bit ADC is 0.5 V. For an analog input of 6.6 V, the digital output of the ADC will be",
  ["1011", "1101", "1100", "1110"], 1,
  "6.6/0.5 = 13.2 → 13 = ==1101== (truncated).", sec=S)
P("A one-shot multivibrator is also known as a ______ multivibrator.",
  ["astable", "monostable", "bistable", "astable/monostable"], 1,
  "One-shot = ==monostable==: one stable state; a trigger gives one pulse of width T = 1.1RC (555).", sec=S)
P("Which among the following decimal codes is a non weighted code?",
  ["8421", "2421", "5421", "Excess 3 code"], 3,
  "==Excess-3== (BCD + 0011) and Gray code are non-weighted; it is self-complementing.", sec=S)
P("For which of the following flip flops is the output clearly defined for all combinations of the two inputs?",
  ["JK flip flop", "RS flip flop", "T flip flop", "Q flip flop"], 0,
  "==JK==: J = K = 1 toggles instead of the forbidden S = R = 1 state of the RS flip-flop.", sec=S)
P("The range of output resistance of a common base transistor configuration is",
  ["less than 100 Ω", "500 Ω to 5 kΩ", "10 kΩ to 50 kΩ", "more than 100 Ω"], 3,
  "CB: input resistance very LOW (≈ 20–100 Ω), output resistance very HIGH (≈ several hundred kΩ). As per the key, ==more than 100 Ω== (the paper probably means 100 kΩ).", sec=S)
P("For the circuit shown (common base; 1 V across the 1 kΩ collector resistor), calculate the collector current.",
  ["100 A", "1 A", "1 mA", "0.01 A"], 2,
  "I_{C} = V_{RC}/R_{C} = 1 V/1 kΩ = ==1 mA==.", fig=(44, 290, 750, 600, 910), sec=S)
P("A tunnel diode oscillator is an example of",
  ["RC oscillators", "crystal oscillators", "tuned circuit oscillators", "negative resistance oscillators"], 3,
  "The tunnel diode has a ==negative resistance region== (between peak and valley) that cancels tank losses. Gunn and IMPATT also give negative resistance.", sec=S)
P("The mobility of an electron in a conductor is expressed in",
  ["m^{2}/V-s", "m/V-s", "m^{2}/V", "m^{2}/s"], 0,
  "μ = v_{d}/E → (m/s)/(V/m) = ==m^{2}/V-s==.", sec=S)
P("A transistor has a current gain of 175. If the base current is 0.1 mA, the collector current is",
  ["0.1 mA", "175 mA", "17.5 mA", "1.75 A"], 2,
  "I_{C} = βI_{B} = 175 × 0.1 = ==17.5 mA==.", sec=S)
P("The superior characteristic of a direct coupled two stage amplifier using similar transistors is its",
  ["temperature stability", "avoidance of frequency sensitive components", "utmost economy", "ability to amplify direct current and low-frequency signals"], 3,
  "No coupling capacitors → ==amplifies dc and very low frequencies==. Its weakness is drift (poor temperature stability).", sec=S)
P("In a transistor, the emitter is",
  ["lightly/moderately doped", "moderately doped", "lightly doped", "heavily doped"], 3,
  "Emitter: ==heavily doped== (supplies carriers); base: thin and lightly doped; collector: moderately doped and largest.", sec=S)

S = DP
P("Modem is an acronym of",
  ["modulation", "demodulation", "modulation and demodulation", "modified demodulation"], 2,
  "MODEM = ==MOdulator–DEModulator==: converts digital data to analog signals for the line and back.", sec=S)

S = MI
P("The power requirement of an LED display is",
  ["40 mW per numeral", "40 μW per numeral", "10 W per numeral", "10 μW per numeral"], 0,
  "LED displays need about ==10–40 mW per segment / numeral== level power (as per key 40 mW). LCD needs only ≈ 10–20 μW per segment.", sec=S)
P("RF spectrum analysis covers a frequency range of",
  ["10 GHz to 40 GHz", "10 MHz to 100 MHz", "10 MHz to 40 GHz", "10 MHz to 10 GHz"], 2,
  "As per the key, an RF spectrum analyser covers about ==10 MHz – 40 GHz==; audio (wave) analysers cover the low-frequency range.", sec=S)
P("A meter has an internal resistance of 100 Ω and requires 1 mA for full scale deflection. It is to be converted to a 10 V ac voltmeter. The total resistance of the half wave rectifier voltmeter circuit is 2250 Ω. Find the sensitivity of the voltmeter on the ac range.",
  ["200 Ω/V", "125 Ω/V", "225 Ω/V", "250 Ω/V"], 2,
  "Sensitivity = total resistance/range = 2250/10 = ==225 Ω/V== (key).\n• Textbook rule: half-wave S_{ac} = 0.45 S_{dc} (= 450 Ω/V for a 1 mA meter); full-wave 0.9 S_{dc}. The paper's data use the given 2250 Ω.", sec=S)
P("Distortion is defined as",
  ["unwanted frequency", "unwanted amplitude", "change in shape of the waveform", "unwanted signal"], 0,
  "As per the key, ==unwanted frequencies== (harmonic distortion: new frequency components not present in the input, measured with a distortion/spectrum analyser). In general terms it shows up as a change in waveform shape.", sec=S)
P("Current in the RF range is measured by",
  ["a simple ammeter", "an ammeter using thermocouples", "multirange ammeters", "an Ayrton shunt"], 1,
  "==Thermocouple ammeters== respond to the heating (true rms) effect and work up to ≈ 50–100 MHz, with no inductance or frequency error from the moving system.", sec=S)
P("A 5 bit converter is used for a dc voltage range of 0–10 V. Find the range (weight) of the MSB.",
  ["10 V", "20 V", "5 V", "50 V"], 2,
  "MSB = ½ of full scale = ==5 V==; LSB = 10/2^{5} = 0.3125 V.", sec=S)
P("A linear displacement transducer (digital encoder) normally uses",
  ["straight binary code", "BCD", "Gray code", "hexadecimal code"], 2,
  "==Gray code==: only one bit changes between adjacent positions, so no large reading errors at transitions.", sec=S)
P("A seven segment LCD display requires a power of",
  ["20 μW/segment", "20 mW/segment", "20 W/segment", "20 nW/segment"], 0,
  "LCD: ==≈ 10–20 μW per segment== (it only modulates light); LED: ≈ 10–40 mW.", sec=S)
P("A multimeter consists of the following components",
  ["ammeter, voltmeter and ohmmeter", "galvanometer only", "ammeter only", "voltmeter only"], 0,
  "Multimeter (AVO meter) = ==Ammeter + Voltmeter + Ohmmeter== around one PMMC movement.", sec=S)
P("A Wheatstone bridge has ratio arms of 1000 Ω (both) and it is balanced with the standard arm adjusted to 2154 Ω. Find the value of the unknown resistance.",
  ["2.154 Ω", "2154 Ω", "2154 × 10^{3} Ω", "1154 Ω"], 1,
  "R_{x} = S × P/Q = 2154 × 1000/1000 = ==2154 Ω==.", sec=S)
P("The power in a 3 phase four wire circuit can be measured by using",
  ["2 wattmeters", "4 wattmeters", "3 wattmeters", "1 wattmeter"], 2,
  "Blondel's theorem: n-wire system needs (n − 1) wattmeters → 4-wire needs ==3 wattmeters==; 3-wire needs 2.", sec=S)
P("The secondary winding of a CT should not be kept open while the primary is carrying current. If the secondary is kept open,",
  ["there is no change", "high voltage will be induced", "low voltage will be induced", "high voltage is induced due to the high flux density, which can cause insulation breakdown"], 3,
  "With the secondary open there is no back-mmf; the whole primary current magnetises the core → ==core saturates, very high voltage is induced → insulation breakdown==, overheating and residual magnetism. Option D gives the complete reason.", sec=S)
# Q154 skipped: same question as 2022 Q191.
P("A PMMC instrument uses a",
  ["taut band", "moving coil", "electrodynamometer", "moving iron type"], 1,
  "PMMC = Permanent Magnet ==Moving Coil==: a light coil moves in the field of a permanent magnet; eddy-current damping on its aluminium former.", sec=S)
P("Improper setting of the range of a multimeter leads to an error called",
  ["random error", "limiting error", "instrumental error", "observational error"], 1,
  "As per the key, ==limiting error==: accuracy is quoted as a % of full scale, so on a range much larger than the reading the % error becomes large. (Using the instrument wrongly is often also called a gross error.)", sec=S)
P("Maxwell's inductance–capacitance bridge is used for the measurement of the inductance of",
  ["low Q coils", "medium Q coils", "high Q coils", "low and medium Q coils"], 1,
  "Maxwell L-C bridge: ==medium Q (1 < Q < 10)==. Hay's bridge: high Q (> 10). Owen: wide range. Anderson: very low Q.", sec=S)
P("______ has the property of high permeability, low loss and small retentivity, hence it is used in current transformers.",
  ["Permendur", "Mumetal", "silicon steel", "Hipernik"], 1,
  "==Mumetal== (Ni-Fe ≈ 77 % Ni): very high permeability, low loss, low retentivity → CT cores and magnetic shielding.", sec=S)
P("Frequency can be measured by using",
  ["Wien's bridge", "Maxwell's bridge", "Schering bridge", "Heaviside Campbell bridge"], 0,
  "==Wien bridge==: f = 1/(2π√(R_{1}R_{2}C_{1}C_{2})). Schering: capacitance/tan δ; Maxwell: inductance; Heaviside-Campbell: mutual inductance.", sec=S)
P("The swamping resistor is used in a PMMC instrument to",
  ["increase the instrument's damping", "reduce the current to safe levels", "compensate for temperature coefficients", "boost the full scale sensitivity"], 2,
  "A ==manganin swamping resistor== in series with the copper coil (ratio ≈ 20–30 : 1) makes the total resistance almost independent of temperature.", sec=S)

S = EM
P("The working principle of a 3-phase induction motor is similar to which of the following?",
  ["synchronous motor", "three phase synchronous reluctance motor", "three phase shaded pole motor", "transformer with secondary shorted"], 3,
  "An induction motor is a ==rotating transformer with a short-circuited secondary== (the rotor). The paper prints “started” — a misprint for shorted.", sec=S)
P("The step angle of a three-phase stepper motor with four rotor teeth is",
  ["0°", "30°", "60°", "90°"], 1,
  "β = 360°/(m × N_{r}) = 360/(3 × 4) = ==30°==.", sec=S)
P("The load taken up by synchronous machines directly depends upon its",
  ["starting torque", "current", "driving torque", "rating"], 2,
  "As per the key, the load shared depends on the ==driving (prime-mover) torque==: raising the steam/water input increases the load angle δ and the power output. Excitation only changes reactive power.", sec=S)
P("A slip ring induction motor runs at 970 rpm on full load when connected to a 50 Hz supply. The synchronous speed is 1000 rpm. Calculate the number of poles and % slip.",
  ["4 poles and 3 % slip", "4 poles and 4 % slip", "8 poles and 3 % slip", "6 poles and 3 % slip"], 3,
  "P = 120f/N_{s} = 6000/1000 = 6; s = (1000 − 970)/1000 = 3 % → ==6 poles, 3 % slip==.", sec=S)
P("Which one of the following is NOT true regarding synchronous motors?",
  ["requires DC excitation at the rotor", "remains at constant speed from no load to full load", "can be made to operate from lagging to leading power factor", "speed decreases with load"], 3,
  "A synchronous motor runs at constant N_{s} at any load (until pull-out) → ==“speed decreases with load” is false==.", sec=S)
P("In a SCIM, the torque with an auto-transformer starter is ______ times the torque with direct switching (where k = transformation ratio / tapping of the auto-transformer).",
  ["k^{2}", "k", "1/k^{2}", "1/k"], 0,
  "Motor voltage = kV → T ∝ V^{2} → T_{st} = ==k^{2}== T_{st(DOL)}; line current also falls to k^{2} times. (Star-delta: 1/3.)", sec=S)
P("In a double squirrel cage induction motor, the outer cage consists of bars of ______ resistance whereas the inner cage consists of ______ resistance copper bars.",
  ["high, high", "high, low", "low, low", "low, high"], 1,
  "Outer cage: ==high R, low X== (brass/bronze) → good starting torque. Inner cage: ==low R, high X== (copper) → efficient running.", sec=S)
# Q168 skipped: same question as 2019 Q42.
P("The permanent magnets used in BLDC motors are",
  ["Alnico magnets", "ceramic (ferrite) magnets", "rare-earth magnets", "all the above"], 3,
  "BLDC motors use ==all of these==: ferrite (cheap), Alnico, and rare-earth NdFeB/SmCo (highest energy).", sec=S)
P("Out of the following conditions, the one which need NOT be met by alternators during parallel operation is",
  ["terminal voltage of each machine must be the same", "the machines must have the same phase", "the machines must have equal power ratings", "the machines must operate at the same frequency"], 2,
  "Synchronising needs equal voltage, frequency, phase sequence and phase. ==Equal ratings are not required==.", sec=S)
# Q171 skipped: same question as 2019 Q40.
P("In a synchronous machine at lagging p.f., for the same field excitation, the terminal voltage decreases from E_{0} to V because of",
  ["under excitation", "over excitation", "lag of power", "drop due to armature resistance and leakage reactance"], 3,
  "V = E_{0} − I(R_{a} + jX_{s}); at lagging pf the ==armature resistance and reactance drops== (X_{s} includes the demagnetising armature reaction) reduce V.", sec=S)
P("The torque of an induction motor is proportional to",
  ["1/V", "√V", "V^{2}", "V^{3}"], 2,
  "T = (3/ω_{s}) × sE_{2}^{2}R_{2}/(R_{2}^{2} + s^{2}X_{2}^{2}) → ==T ∝ V^{2}==.", sec=S)
# Q174 skipped: same question as 2024 Paper II Q50.
P("A D.C. compound generator having full load terminal voltage equal to the no-load voltage is called a ______ generator.",
  ["under compounded", "over compounded", "flat compounded", "shunt"], 2,
  "==Flat compounded==: V_{FL} = V_{NL}. Over-compounded: V_{FL} > V_{NL}; under-compounded: V_{FL} < V_{NL}.", sec=S)
P("If the secondary turns of a transformer are doubled and the primary voltage is reduced by half, the secondary voltage will",
  ["be halved", "be four times high", "not change", "be reduced to a quarter"], 2,
  "V_{2} = V_{1} × N_{2}/N_{1} → (½V_{1}) × (2N_{2}/N_{1}) = ==unchanged==.", sec=S)
P("The core flux of a practical transformer with a resistive load",
  ["decreases with increased load", "increases linearly with load", "increases as the square root of the load", "is constant with load changes"], 3,
  "φ_{m} = V_{1}/(4.44fN_{1}) → for a fixed supply voltage the mutual ==flux stays (nearly) constant== from no load to full load. That is why core loss is a constant loss.", sec=S)
P("The induced emf in a dc machine running at 500 rpm is 120 V. The induced emf when the machine runs at 800 rpm (same flux) will be",
  ["320 V", "216 V", "192 V", "160 V"], 2,
  "E ∝ N → 120 × 800/500 = ==192 V==.", sec=S)
P("The current drawn by a 220 V DC motor having armature resistance 0.5 Ω and back emf 200 V is",
  ["20 A", "40 A", "10 A", "80 A"], 1,
  "I_{a} = (V − E_{b})/R_{a} = 20/0.5 = ==40 A==.", sec=S)
P("Wave winding is suitable for ______ current, ______ voltage D.C. generators.",
  ["high, low", "high, high", "low, low", "low, high"], 3,
  "Wave: A = 2 parallel paths → ==low current, high voltage==. Lap: A = P → high current, low voltage.", sec=S)
P("An ideal transformer is one which has",
  ["no losses and no magnetic leakage", "interleaved primary and secondary windings", "a common core for primary and secondary windings", "a core made of stainless steel and windings of pure copper"], 0,
  "Ideal transformer: ==zero losses (R = 0, no core loss), no leakage flux==, infinite permeability core (zero magnetising current).", sec=S)
P("A single phase transformer of 500 kVA, 3300/500 V, 50 Hz has a maximum efficiency of 96 % which occurs at 78 % of full load at 0.85 power factor. The copper loss of the transformer at that load is",
  ["5,630 W", "4,320 W", "5,799 W", "6,630 W"], 3,
  "Output at 78 % load = 0.78 × 500 × 0.85 = 331.5 kW. At maximum efficiency, Cu loss = core loss = ½ × total loss.\nAs per the key, total loss is taken as 4 % of output = 13.26 kW → Cu loss = ==6,630 W==.\n• Strictly, losses = 331.5/0.96 − 331.5 = 13.81 kW → Cu loss ≈ 6,906 W; 6,630 W is the closest option.\n• Full-load Cu loss would be 6.63/0.78^{2} ≈ 10.9 kW.", sec=S)
P("The most feasible connection in three phase transformers to allow the flow of third harmonic current, to maintain a sinusoidal line voltage, will be",
  ["delta – delta", "open delta", "star – star", "star – delta"], 3,
  "A delta winding gives a closed path for the third harmonic (zero-sequence) magnetising current, so the flux and voltages stay sinusoidal. As per the key, ==star–delta==; star–star without a neutral or tertiary has the problem.", sec=S)
P("A series motor has a resistance of 2 Ω and runs at 800 rpm on a 220 V supply taking a current of 10 A. The induced emf after connecting a resistance of 5 Ω in series with it (same load current) is",
  ["110 V", "140 V", "150 V", "200 V"], 2,
  "E_{b} = 220 − 10 × (2 + 5) = ==150 V== (speed falls to 800 × 150/200 = 600 rpm).", sec=S)
P("In a transformer, the mechanical stress in the audible band resulting in humming noise is mainly due to",
  ["poor lamination", "transformer oil deterioration", "tank wall corrosion", "magnetostriction"], 3,
  "==Magnetostriction==: the core laminations change length with flux at twice supply frequency (100 Hz) → hum.", sec=S)

S = PE
P("The voltage and current waveforms of regenerative braking of a separately excited DC motor by chopper control are shown. Identify the energy storage period and the duty (energy delivery) period.",
  ["t_{on} ≤ t ≤ T | 0 ≤ t ≤ t_{on}", "0 ≤ t ≤ t_{on} | t_{on} ≤ t ≤ T", "0 ≤ t ≤ T | t_{off} ≤ t ≤ T", "T ≤ t_{on} ≤ t_{on} | t_{on} ≤ t ≤ T"], 1,
  "Chopper ON (==0 ≤ t ≤ t_{on}==): armature is shorted, i_{a} rises, energy is stored in L_{a}.\nChopper OFF (==t_{on} ≤ t ≤ T==): stored energy + E is pushed into the source through the diode (V_{a} = V_{s}).", fig=(58, 280, 225, 615, 365), sec=S)
P("Which of the following statements are correct?\n(1) In off-line UPS, there is no momentary interruption\n(2) In on-line UPS, there is no momentary interruption\n(3) The rating of the batteries is expressed in watt-hour\n(4) Nickel-cadmium batteries are better than lead-acid batteries in UPS",
  ["(1), (4)", "(2), (3)", "(1), (3)", "(2), (4)"], 3,
  "(1) false — off-line UPS has a short transfer break. (2) true. (3) false — battery capacity is rated in ampere-hour (Ah). (4) true as per key (longer life, robust).\n→ ==(2), (4)==.", sec=S)
P("For a constant torque load, increasing the rotor resistance of an induction motor supplied from a balanced 3φ supply will",
  ["increase the speed", "decrease the speed", "keep the speed unchanged", "increase the stator current"], 1,
  "In the low-slip region T ∝ s/R_{2}; for the same T, slip rises with R_{2} → ==speed decreases== (rotor-resistance speed control).", sec=S)
P("With constant margin angle control of a synchronous motor, for successful commutation of the thyristor in the converter, the duration γ for which the outgoing thyristor is reverse biased after its current has fallen to zero should satisfy (t_{q} = turn-off time, ω = motor frequency)",
  ["γ > ωt_{q}", "γ < ωt_{q}", "γ = ωt_{q}", "γ = 1/(ωt_{q})"], 0,
  "The margin angle must give at least the turn-off time: ==γ > ωt_{q}==; otherwise the thyristor re-conducts (commutation failure).", sec=S)
P("A DC chopper with an ON time of 1.5 ms in an overall cycle time of 3 ms is supplied from a 200 V DC source. The average and rms values of the load voltage are respectively",
  ["100 V, 50 V", "141.42 V, 100 V", "50 V, 100 V", "100 V, 141.42 V"], 3,
  "D = 0.5. V_{avg} = DV_{s} = 100 V; V_{rms} = √D × V_{s} = 141.42 V → ==100 V, 141.42 V==.", sec=S)
P("______ are suitable only for one-quadrant operation.",
  ["half-wave converters", "full-wave converters", "semi-converters", "dual converters"], 2,
  "==Semi-converter== (with freewheeling action): V_{o} and I_{o} both positive → 1st quadrant only. Full converter: 2 quadrants; dual converter: 4.", sec=S)
P("A separately excited DC motor is fed from a 220 V DC source. The load torque is 30 N m at a speed of 1000 rpm. The motor has R_{a} = 1 Ω, L_{a} = 20 mH and K_{m} = 1.5 V-s/rad. What is the armature current?",
  ["45 A", "20 A", "13.3 A", "24.9 A"], 1,
  "T = K_{m}I_{a} → I_{a} = 30/1.5 = ==20 A==.", sec=S)
P("An IGCT is a\n(1) three layer device (2) four terminal device (3) voltage controlled device (4) current controlled device (5) hard turn-on device (6) hard turn-off device\nThe correct statements are",
  ["(1), (3), (6)", "(1), (2), (4), (5)", "(3), (5)", "(4), (6)"], 3,
  "IGCT = GTO with an integrated low-inductance gate driver: four-layer, three-terminal, ==current controlled, hard turn-off== (whole anode current is diverted to the gate) → (4), (6).", sec=S)
P("In single-pulse modulation used in PWM inverters, V_{S} is the input DC voltage. To eliminate the third harmonic, the required pulse width and the corresponding RMS value of the fundamental component of output voltage are respectively",
  ["120°, 2√2V_{S}/π", "60°, 4V_{S}/π", "60°, 2√3V_{S}/π", "120°, √6V_{S}/π"], 3,
  "V_{n(rms)} = (4V_{S}/nπ√2) sin(nd), pulse width 2d.\nThird harmonic is zero when sin 3d = 0 → d = 60° → pulse width ==120°==.\nV_{1} = (4V_{S}/π√2)(sin 60°) = (2√2V_{S}/π)(√3/2) = ==√6 V_{S}/π ≈ 0.78 V_{S}==.\nNote: the copy's tick is on (A); 2√2V_{S}/π (0.9 V_{S}) is the fundamental of a full 180° square wave, not of a 120° pulse.", sec=S)
P("Switching off devices with the help of their gate or base current is called",
  ["line commutation", "self commutation", "load commutation", "gate commutation"], 3,
  "Turning off by a gate/base signal (GTO, BJT, MOSFET, IGBT) = ==gate commutation==. Line/load commutation use the ac supply or the load.", sec=S)
P("SCRs and diodes are assumed to be ideal switches when\n(i) there is no voltage drop across them\n(ii) no reverse current exists under reverse voltage conditions\n(iii) t_{on} = t_{off} = 0\n(iv) the holding current is zero",
  ["(i) and (ii)", "(i) and (iv)", "(i), (iii) and (iv)", "(i), (ii), (iii) and (iv)"], 3,
  "An ideal switch has zero on-drop, zero leakage, zero switching times and needs no holding current → ==all four==.", sec=S)
P("Which type of commutation is essential for a PWM inverter employing thyristors as switches?",
  ["line commutation", "forced commutation", "load commutation", "self commutation"], 1,
  "A dc-input inverter has no natural current zero, and PWM needs many turn-offs per cycle → ==forced commutation==.", sec=S)
P("The average output voltage of a full-wave diode rectifier with a center-tapped transformer is",
  ["2V_{m}/π", "V_{m}/π", "V_{m}/2π", "V_{m}/(√2π)"], 0,
  "Full wave: V_{dc} = ==2V_{m}/π== = 0.637V_{m}; half wave: V_{m}/π.", sec=S)
P("In the switching characteristics of thyristors, the delay time can be decreased by applying ______ gate current and ______ forward voltage between anode and cathode.",
  ["high and more", "high and less", "low and more", "low and less"], 0,
  "Delay time falls with ==higher gate current and higher forward anode voltage==.", sec=S)
P("A single-phase full bridge inverter can operate in load commutation mode if the load consists of",
  ["RL", "RLC critically damped", "RLC under damped", "RLC overdamped"], 2,
  "Load commutation needs the load current to lead / pass through zero naturally → ==under-damped RLC== (series resonant inverter).", sec=S)
