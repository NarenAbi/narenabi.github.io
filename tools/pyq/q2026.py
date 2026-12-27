# TNPSC CTSE (Non-Interview Posts) 2026 Paper II, EEE (Code 400), 20.08.2026 AN. P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")



S = RE
P("As per MNRE, a wind farm requires ______ in sites having wind power density in excess of ______ at 50 m hub-height.",
  ["12 hectares/MW, 200 W/m^{2}", "200 acres/MW, 12 W/m^{2}", "12 acres/MW, 200 W/m^{2}", "1200 hectares/MW, 102 W/m^{2}"], 0,
  "MNRE norms: about ==12 hectares per MW== of installed capacity, at sites with wind power density ==above 200 W/m^{2} at 50 m== hub height.", sec=S)
P("Based on specific energy (Ragone plot), arrange in ascending order.\n1. Fuel cell 2. Lead acid battery 3. Li-ion battery 4. Electrolytic capacitor 5. Super capacitor",
  ["4, 5, 2, 3, 1", "1, 2, 3, 4, 5", "1, 3, 4, 5, 2", "4, 2, 3, 5, 1"], 0,
  "Specific energy (Wh/kg), lowest to highest: electrolytic capacitor < supercapacitor < lead-acid (≈ 35) < Li-ion (≈ 150–250) < fuel cell → ==4, 5, 2, 3, 1==.\n• Specific POWER order is almost the reverse — capacitors are highest.", sec=S)
P("State an advantage of wind energy.",
  ["design is complex", "wind energy is irregular", "energy is tapped free of fuel cost", "it is capital intensive"], 2,
  "The fuel (wind) is free and pollution-free → ==no fuel cost==. The other options are disadvantages.", sec=S)
# Q4 skipped: same question as 2022 Q106.
P("Small Hydro Plants (SHPs) have",
  ["high head and small capacity", "low head and small capacity", "low head and large capacity", "large head and large capacity"], 1,
  "SHPs (up to 25 MW in India) are usually run-of-river schemes with ==low head and small capacity==.", sec=S)
P("What is the formula for the “grid short circuit impedance angle ratio”?",
  ["X/R", "V/I", "X/Y", "R/Z"], 0,
  "The grid impedance angle is described by the ==X/R ratio== (tan θ = X/R). The short-circuit ratio (SCR) = grid fault MVA/plant MVA is a separate measure of grid strength.", sec=S)
P("The total power available in the wind stream is",
  ["P = VI", "P = ½ρAV^{3}", "P = W/Δt", "P = V^{3}/R"], 1,
  "==P = ½ρAV^{3}==: power ∝ cube of wind speed, ∝ swept area (D^{2}). Maximum extractable = 16/27 of this (Betz).", sec=S)
P("Grid connected wind generators usually have a maximum penetration of",
  ["10 to 20 %", "20 to 30 %", "30 to 40 %", "40 to 50 %"], 0,
  "As per the key, the usual limit is ==10–20 %== of grid capacity (higher penetration needs storage and strong grid support).", sec=S)
P("Which electric vehicle architecture involves two power sources feeding power together to propel the vehicle?",
  ["parallel hybrid", "battery electric vehicle", "series hybrid", "plug-in hybrid"], 0,
  "In a ==parallel hybrid== both the engine and the electric motor are mechanically coupled to the wheels and can propel the vehicle together.\n• In a series hybrid only the motor drives the wheels; the engine just runs a generator.\nNote: the copy's tick is on series hybrid.", sec=S)
P("The polymer electrolyte membrane fuel cell is also termed the",
  ["phosphoric acid fuel cell", "solid oxide fuel cell", "alkaline fuel cell", "proton exchange membrane fuel cell"], 3,
  "PEMFC = ==Proton Exchange Membrane== fuel cell (Nafion membrane, ≈ 80 °C) — used in vehicles.", sec=S)
P("The device used to measure 50/60 Hz sinusoidal waveforms of voltages and currents at a high sampling rate (up to 1200 samples/second) using a microprocessor and GPS is the",
  ["Intelligent Electronic Device", "Phasor Measurement Unit", "Phasor Data Concentrator", "Advanced Voltmeter"], 1,
  "==PMU==: GPS time-stamped synchrophasors (WAMS). Many PMUs feed a Phasor Data Concentrator.", sec=S)
P("During day time, the surface wind flows",
  ["from sea to land", "from land to sea", "on sea only", "on land surface only"], 0,
  "By day land heats faster → air rises over land → ==sea breeze, sea to land==. At night the land breeze blows from land to sea.", sec=S)
P("In a horizontal axis wind turbine, the gear box is located",
  ["at the ground in the control room", "at the bottom of the tower", "at the top of the tower", "inside and in the middle of the tower"], 2,
  "HAWT: gearbox and generator are in the ==nacelle at the top of the tower==. (A VAWT can have them at ground level.)", sec=S)

S = DP
P("There are ______ ways in which finite word length affects the performance of FIR digital filters.",
  ["2", "5", "4", "6"], 2,
  "As per the key, ==4==: (1) input (A/D) quantization, (2) coefficient quantization, (3) product round-off, (4) overflow in addition.", sec=S)

S = RE
P("In solar PV system FSCC (fractional short circuit current) MPP tracking, I_{mpp} can be estimated by multiplying I_{sc} by a constant k, where",
  ["0.78 < k < 0.92", "0.68 < k < 0.72", "0.48 < k < 0.62", "0.28 < k < 0.32"], 0,
  "FSCC: I_{mpp} ≈ k I_{sc}, ==k ≈ 0.78–0.92==. Fractional open circuit voltage: V_{mpp} ≈ (0.71–0.78) V_{oc}.", sec=S)
P("Typically a silicon solar PV module of one square foot gives a peak output power of",
  ["10 to 12 kW", "10 to 12 W", "10 to 12 MW", "10 to 12 TW"], 1,
  "1 ft^{2} ≈ 0.093 m^{2}; at 1000 W/m^{2} and ≈ 12 % efficiency → ==≈ 10–12 W==.", sec=S)

S = EC
P("One electrical energy unit is equal to 1 kilowatt-hour (kWh), which is equivalent to",
  ["3600 kJ", "4.182 J", "1055 J", "3600 J"], 0,
  "1 kWh = 1000 W × 3600 s = 3.6 × 10^{6} J = ==3600 kJ== (= 860 kcal).", sec=S)

S = DP
P("Find the number of complex multiplications required for a 16 point DFT.",
  ["256", "64", "216", "1024"], 0,
  "Direct DFT: N^{2} = ==256== complex multiplications (N(N − 1) = 240 complex additions).\n• Radix-2 FFT: (N/2)log_{2}N = 32.", sec=S)

S = RE
P("What is the best time to use solar panels to receive the maximum amount of radiation?",
  ["6 am – 9 am", "9 am – 11 am", "11 am – 2 pm", "2 pm – 5 pm"], 2,
  "Around solar noon (==11 am – 2 pm==) the sun is highest and the air mass is least.", sec=S)
P("Measurement of solar radiation shows that 99 % of the sun's radiation is obtained up to a wavelength of",
  ["5 μm", "6 μm", "3 μm", "4 μm"], 3,
  "As per the key, ==99 % lies below about 4 μm== (roughly 0.25–4 μm: ultraviolet, visible and near infrared). Peak ≈ 0.48 μm.", sec=S)
P("What instrument is used to measure (global) solar radiation?",
  ["galvanometer", "pyranometer", "thermometer", "calorimeter"], 1,
  "==Pyranometer==: global (beam + diffuse) on a horizontal surface. Pyrheliometer: beam only. Sunshine recorder: hours of sunshine.", sec=S)
P("Which of the following is incorrectly paired?\n1. Worldwide potential of tidal energy – 63800 MW\n2. Worldwide potential of wind energy – 370 TW\n3. Worldwide potential of solar energy – 89000 TW\n4. Worldwide potential of fossil fuel – 5 TW",
  ["1", "2", "3", "4"], 3,
  "As per the key, ==pair 4 is incorrect==: fossil fuels are a finite stock, not a renewable flow, and world energy use alone is ≈ 18 TW. Solar reaching the surface ≈ 89,000 TW; wind ≈ 370 TW.", sec=S)
P("The energy from the sun received on a unit area perpendicular to the solar rays at the mean earth-sun distance, outside the atmosphere, is the solar constant. Its value is",
  ["1000 W/m^{2}", "1367 W/m^{2}", "900 W/m^{2}", "800 W/m^{2}"], 1,
  "Solar constant I_{sc} ≈ ==1367 W/m^{2}== (≈ 1353–1367). At the ground on a clear day ≈ 1000 W/m^{2} (STC).", sec=S)
P("What are the main features of renewable energy sources?",
  ["storable", "erasable", "depletable", "regenerative or inexhaustible"], 3,
  "Renewable sources (solar, wind, hydro, biomass) are ==continuously replenished — inexhaustible==. Fossil fuels are depletable.", sec=S)
P("How many solar cells are connected together to get a minimum of 12 volts from a solar panel?",
  ["12 cells", "18 cells", "36 cells", "54 cells"], 2,
  "A Si cell gives ≈ 0.5–0.6 V. A standard “12 V” module uses ==36 cells in series== (V_{oc} ≈ 21 V, V_{mp} ≈ 17 V) — enough to charge a 12 V battery.", sec=S)

S = DP
P("The bilinear transformation that maps a point in the Z-plane to a point in the S-plane is given by",
  ["s = (2/T)(1 − z^{−1})/(1 + z^{−1})", "s = (2/T)(1 + z^{−1})/(1 − z^{−1})", "s = (1/T)(1 − z^{−1})/(1 + z^{−1})", "s = (1/T)(1 + z^{−1})/(1 + z^{−1})"], 0,
  "Bilinear (Tustin): ==s = (2/T)(1 − z^{−1})/(1 + z^{−1})==. It maps the whole jΩ axis onto the unit circle (no aliasing) with frequency warping Ω = (2/T)tan(ω/2).", sec=S)
P("The discrete system y(n) = x(n) + n x(n − 1) is",
  ["time variant", "time invariant", "neither time variant nor invariant", "none"], 0,
  "The coefficient n changes with time: delaying the input gives x(n − k) + n x(n − k − 1), but y(n − k) = x(n − k) + (n − k)x(n − k − 1) → ==time variant== (it is linear).", sec=S)
P("In FDM, signals are modulated onto separate carrier frequencies by using",
  ["AM and FM", "only FM", "only AM", "either AM or FM"], 0,
  "As per the key, ==AM and FM== are both used in FDM (e.g. AM/SSB in telephone FDM, FM in FM radio broadcast). Each message gets its own carrier band separated by guard bands.", sec=S)
P("Adaptive delta modulation minimizes",
  ["slope overload distortion and granular noise", "quantizer error", "filter error", "comparative error"], 0,
  "ADM varies the step size: large steps on steep slopes (less ==slope overload==), small steps on flat parts (less ==granular noise==).", sec=S)
P("The computation of the DFT and IDFT requires ______ complex multiplications and ______ complex additions respectively.",
  ["N^{2} and N(N − 1)", "N(N − 1) and N^{2}", "N^{2} and N − 1", "N and N(N − 1)"], 0,
  "Direct DFT/IDFT: ==N^{2} complex multiplications and N(N − 1) complex additions==. FFT: (N/2)log_{2}N and N log_{2}N.", sec=S)
P("The following statements describe features of the 8253 timer. Identify the correct one(s).\n(1) Three independent 16-bit down counters\n(2) Each counter can be programmed in six different modes\n(3) The three counters are identical, presettable and can be programmed for either binary or BCD count",
  ["(1) only", "(2) only", "(1), (2) and (3)", "(2) and (3) only"], 2,
  "8253: ==three independent 16-bit down counters, 6 modes (0–5), binary or BCD== → all three are true. Max clock 2.6 MHz (8254: 10 MHz).", sec=S)
P("The 8051 μC has ______ ROM and ______ RAM.",
  ["4 KB, 128 B", "128 B, 4 KB", "4 B, 128 KB", "128 KB, 4 B"], 0,
  "8051: ==4 KB on-chip ROM, 128 bytes RAM==, 4 ports (32 I/O lines), 2 timers, 1 serial port, 5 interrupt sources.", sec=S)
P("Which port of the 8255 PPI is used for performing the handshaking function with the interfaced devices?",
  ["port A and C", "port B and C", "port A, B and C", "port A and B"], 2,
  "In modes 1 and 2, ==port C lines provide the handshake signals== (STB, IBF, OBF, ACK, INTR) for the data transfers of ports A and B. As per the key, ports A, B and C together take part in handshake I/O.", sec=S)
P("The microprocessor gets interrupted by this mode of operation of the 8253 programmable timer",
  ["mode 5", "mode 2", "mode 0", "mode 1"], 2,
  "==Mode 0 – interrupt on terminal count==: OUT goes high at count zero and interrupts the CPU. Mode 1: one-shot; 2: rate generator; 3: square wave; 4/5: strobes.", sec=S)
P("The number of active flags in the flag register of the 8086 is",
  ["5", "6", "9", "10"], 2,
  "8086: ==9 flags== — 6 status (CF, PF, AF, ZF, SF, OF) + 3 control (TF, IF, DF). The 8085 has 5.", sec=S)

S = PE
P("The variation of terminal voltage with frequency (for an induction motor drive) is shown in the figure. Which of the following statements are true?\n(1) Between O and A, V/f is maintained constant\n(2) After point A, V/f is maintained constant\n(3) After point A, V is increased\n(4) After point A, V is kept constant",
  ["(1) and (2) are true", "(3) and (4) are true", "(1) and (3) are true", "(1) and (4) are true"], 3,
  "Below base frequency (O to A): ==V/f constant== → constant flux, constant torque.\nAbove base (after A): ==V held at rated value== → flux weakening, constant power region.", fig=(13, 240, 245, 640, 445), sec=S)
P("In a 3φ, 4 pole, 50 Hz synchronous motor, the frequency, pole number and load torque are all halved. The motor speed will be",
  ["1500 rpm", "750 rpm", "3000 rpm", "1800 rpm"], 0,
  "N_{s} = 120f/P = 120 × 25/2 = ==1500 rpm== — unchanged; load torque does not affect synchronous speed.", sec=S)
P("The speed of a 415 V, 3φ, 50 Hz, 2850 rpm induction motor is controlled using an inverter with V/f control. The motor runs with an inverter output frequency of 40 Hz and with half the rated slip. The running speed of the motor is",
  ["2800 rpm", "1225 rpm", "2340 rpm", "1800 rpm"], 2,
  "Rated: N_{s} = 3000 rpm (2 pole), s = 0.05.\nAt 40 Hz: N_{s} = 2400 rpm, s = 0.025 → N = 2400 × 0.975 = ==2340 rpm==.", sec=S)
P("A DC chopper feeds the armature circuit of a DC motor. If the value of the back emf is increased by 10 %, the current ripple will",
  ["increase by 10 %", "decrease by 10 %", "remain the same", "be doubled"], 2,
  "Ripple Δi ≈ V_{s}D(1 − D)T/L — it depends on supply voltage, duty ratio, period and inductance, ==not on E_{b}== → unchanged.", sec=S)
P("Methods applicable only to control the speed of three phase wound rotor induction motors are\n(i) stator voltage control (ii) stator frequency control (iii) stator voltage and frequency control (iv) stator current control (v) static rotor-resistance control (vi) slip-energy recovery control",
  ["(i), (ii), (iv), (vi)", "(i), (ii), (iii), (iv)", "(v), (vi)", "(i), (v), (vi)"], 2,
  "Both need access to the rotor circuit through slip rings → ==(v) rotor-resistance and (vi) slip-energy recovery (Kramer, Scherbius)== are only for wound rotor motors. Stator-side methods suit cage motors too.", sec=S)
P("A separately excited DC motor fed from a 1φ full converter with firing angle 60° runs at 1000 rpm. If this motor is connected to a 1φ semi converter with the same firing angle of 60°, the motor will run at (neglect armature drop)",
  ["2000 rpm", "3000 rpm", "1500 rpm", "1450 rpm"], 2,
  "Full: V = (2V_{m}/π)cos 60° = V_{m}/π. Semi: V = (V_{m}/π)(1 + cos 60°) = 1.5V_{m}/π.\nN ∝ V → 1000 × 1.5 = ==1500 rpm==.", sec=S)
P("The relation between torque T and speed ω in fans and compressors is",
  ["T ∝ √ω", "T ∝ ω^{2}", "T ∝ ω", "T ∝ 1/ω"], 1,
  "Fans, blowers, centrifugal pumps: ==T ∝ ω^{2}== (power ∝ ω^{3}). Hoists/conveyors: T constant; traction: T ∝ 1/ω.", sec=S)
P("A single phase voltage source inverter is operating with a pure inductive load. The supply voltage is constant and free from inductance. The current through the load is a",
  ["sine wave", "square wave", "pulsed wave", "triangular wave"], 3,
  "The VSI gives a square-wave voltage ±V_{s}. For a pure inductor di/dt = v/L = ±V_{s}/L → the current ramps up and down linearly → ==triangular wave== (peak V_{s}T/4L).\nNote: the copy's tick is on sine wave.", sec=S)
P("In single pulse modulation of a PWM inverter, the 5th harmonic can be eliminated if the pulse width is equal to",
  ["30°", "72°", "36°", "108°"], 1,
  "Harmonic n vanishes when sin(nd) = 0, pulse width 2d. n = 5: 5d = 180° → d = 36° → pulse width ==72°== (or 144°). For the 3rd harmonic: 120°.", sec=S)
P("Consider a MOSFET with C_{gs} = 4000 pF. From the basic charge–potential relationship Q = CV, the voltage across the gate-source capacitance that would develop for a charge Q of 1 μC is",
  ["50 V", "250 μV", "250 mV", "250 V"], 3,
  "V = Q/C = 10^{−6}/(4 × 10^{−9}) = ==250 V==.", sec=S)
P("Voltage ripple factor is defined as the ratio of the",
  ["ripple voltage to the average output voltage", "ripple voltage to the rms output voltage", "rms output voltage to the average output voltage", "average output voltage to the ripple voltage"], 0,
  "RF = ==V_{ac(rms ripple)}/V_{dc}== = √(FF^{2} − 1). Half wave 1.21, full wave 0.482. (V_{rms}/V_{dc} is the form factor.)", sec=S)
P("Inductors and capacitors used in switched-mode regulators act as",
  ["energy storage elements", "filter elements", "energy storage elements and filter elements", "boosting elements"], 2,
  "In buck/boost converters L and C ==store and transfer energy each cycle and also filter== the ripple from the output.", sec=S)
P("For power semiconductor devices, a junction with a ______ doped layer on one side is required for a ______ breakdown voltage.",
  ["lightly, low", "lightly, large", "heavily, low", "heavily, large"], 1,
  "A ==lightly doped (n^{−} drift) layer== gives a wide depletion region → ==high breakdown voltage==, at the cost of higher on-state resistance.", sec=S)
P("Which of the following speed control methods of a three phase induction motor is similar to the armature-voltage speed control of a DC motor?",
  ["stator voltage and frequency control", "stator voltage control", "stator current control", "static rotor-resistance control"], 0,
  "==V/f control== keeps flux constant and gives constant-torque operation with speed changed smoothly below base — like armature voltage control of a dc motor. (Field weakening above base ↔ dc field control.)", sec=S)
# Q50 skipped: same question as 2024 Paper I Q60.
S = CS
P("The gain crossover frequency is the frequency at which the open-loop magnitude on the Bode magnitude plot is",
  ["30 dB", "0 dB", "180 dB", "90 dB"], 1,
  "ω_{gc}: |GH| = 1 = ==0 dB== (phase margin is read here). ω_{pc}: phase = −180° (gain margin read here).", sec=S)
P("The nature of the transient response of a linear control system depends upon the",
  ["system poles", "type of the input", "system zeros", "both system poles and zeros"], 0,
  "The ==poles== (roots of the characteristic equation) decide the nature — overdamped, underdamped, oscillatory, stable or not. Zeros only change the amplitudes of each mode.", sec=S)
P("The compensator realised using op-amp circuits for G(s) = K_{c}(αTs + 1)/(Ts + 1), where α < 1, K_{c} > 0 and T > 0, gives",
  ["proportional plus integrator action", "proportional plus gain limited integrator action", "proportional plus derivative action", "proportional plus bandwidth-limited derivative action"], 1,
  "α < 1 → pole at −1/T is nearer the origin than the zero at −1/αT → ==lag compensator==, which behaves like a PI controller whose integral gain is limited → proportional plus gain-limited integrator.\n• α > 1 would give a lead (bandwidth-limited PD) compensator.", sec=S)
P("The state equation and initial condition vector of a linear time invariant system are ẋ = [1 0; 1 1]x, x_{0} = [1; 0]. The solution of the state equation is",
  ["[te^{t}; e^{t}]", "[e^{t}; te^{t}]", "[te^{t} e^{t}]", "[e^{t} te^{t}]"], 1,
  "ẋ_{1} = x_{1} → x_{1} = e^{t}. ẋ_{2} = x_{1} + x_{2} = e^{t} + x_{2}, x_{2}(0) = 0 → x_{2} = te^{t}.\n→ x(t) = ==[e^{t}; te^{t}]== (a column vector).", sec=S)
P("A unity feedback control system has an open loop transfer function G(s) = 10/[s(s + 2)(s + 1)]. The angles of the asymptotes are",
  ["±60°", "±30°", "±20°", "±40°"], 0,
  "P − Z = 3 → θ = (2q + 1)180°/3 = ==±60° and 180°==. Centroid = (0 − 2 − 1)/3 = −1.", sec=S)
P("The modal (diagonal) canonical representation of the closed loop transfer function Y(s)/U(s) = 20(s + 2)/[(s + 3)(s + 4)] is",
  ["A = [−4 0; 0 −3]; B = [40; −20]; C = [1 1]", "A = [4 0; 0 3]; B = [40; −20]; C = [1 1]", "A = [−4 0; 0 −3]; B = [20; 20]; C = [1 1]", "A = [−4 0; 0 −3]; B = [20; 0]; C = [1 1]"], 0,
  "Partial fractions: 20(s + 2)/[(s + 3)(s + 4)] = −20/(s + 3) + 40/(s + 4).\nWith poles −4, −3 on the diagonal: ==A = diag(−4, −3), B = [40; −20], C = [1 1]==.", sec=S)
P("The open loop transfer function is G(s) = 10000/[s(s + 10)^{2}]. The magnitude of G(s) in dB at ω = 20 rad/s is",
  ["0 dB", "10 dB", "20 dB", "30 dB"], 0,
  "|G(j20)| = 10000/[20 × (20^{2} + 10^{2})] = 10000/(20 × 500) = 1 → ==0 dB== (ω = 20 is the gain crossover).", sec=S)
P("The transfer function of a compensating network is G_{c}(s) = (s + z)/(s + p). When |z| < |p|, the network is called a",
  ["phase-lag network", "phase-lead network", "phase lead-lag network", "phase shifting network"], 1,
  "Zero nearer the origin than the pole → positive phase angle → ==phase lead==. (|p| < |z| → lag.)", sec=S)
P("The steady state error for G(s) = (s/k)(s + k)/[(s + 1)(s + 16)] with position error constant 100 is",
  ["2", "0.5", "4", "−0.5"], 3,
  "As per the key, ==−0.5==.\n• Note: the question is not well formed as printed. With the given G(s), K_{p} = lim G(s) = 0 (a zero at the origin), and with K_{p} = 100 the usual step error would be 1/(1 + K_{p}) = 1/101 — none of the options. Revise the rule e_{ss} = 1/(1 + K_{p}) for a step, 1/K_{v} for a ramp.", sec=S)
P("The system with characteristic equation s^{4} + 2s^{3} + 3s^{2} + 6s + K = 0, by the Routh–Hurwitz criterion, is",
  ["unstable for all values of K", "stable for K ≥ 0", "stable for K < 0", "stable for all values of K"], 0,
  "Routh: s^{4}: 1 3 K; s^{3}: 2 6; s^{2}: (6 − 6)/2 = 0 → replace by ε, K; s^{1}: (6ε − 2K)/ε → large negative for K > 0 → two sign changes.\nFor K ≤ 0 the coefficient condition fails. → ==unstable for all K==.", sec=S)
P("A second order system has a damping ratio of 0.6 and a natural frequency of oscillation of 12 rad/s. The damped frequency of oscillation is",
  ["9.6 rad/s", "96 rad/s", "√9.6 rad/s", "√96 rad/s"], 0,
  "ω_{d} = ω_{n}√(1 − ζ^{2}) = 12 × 0.8 = ==9.6 rad/s==.", sec=S)
# Q62 skipped: same question as 2019 Q39.
P("Determine the forward path gains from the signal flow graph shown.",
  ["P_{1} = K_{1}K_{2}K_{3}K_{4} and P_{2} = K_{1}K_{2}K_{3}K_{6}", "P_{1} = K_{1}K_{2}K_{3}K_{4} and P_{2} = K_{1}K_{2}K_{8}", "P_{1} = K_{1}K_{2}K_{7} and P_{2} = K_{1}K_{2}K_{3}K_{5}", "P_{1} = K_{1}K_{2}K_{3}K_{4}K_{5} and P_{2} = K_{1}K_{2}K_{3}K_{4}K_{8}"], 1,
  "Forward paths go from X_{1} to X_{5} without touching any node twice:\n• X_{1} → X_{2} → X_{3} → X_{4} → X_{5}: ==K_{1}K_{2}K_{3}K_{4}==\n• X_{1} → X_{2} → X_{3} → X_{5} (branch K_{8}): ==K_{1}K_{2}K_{8}==\nK_{5} (self loop), K_{6} and K_{7} are feedback loops.", fig=(23, 120, 245, 690, 400), sec=S)
P("In the Routh stability criterion, the number of sign changes in the elements of the first column of the Routh array corresponds to the number of roots of the characteristic equation in the",
  ["right half of the s-plane", "left half of the s-plane", "both left and right of the s-plane", "only at the origin of the s-plane"], 0,
  "Number of sign changes = number of ==right-half-plane roots==; no sign change → stable.", sec=S)
P("The Laplace transform of the output of a linear system is equal to its transfer function when the input is",
  ["a sinusoid", "an impulse function", "a ramp", "a step"], 1,
  "R(s) = 1 for a unit ==impulse== → C(s) = G(s); the impulse response is the inverse Laplace of the TF.", sec=S)

S = PS
P("______ relays are used to protect transformers against external short circuits and overloads.",
  ["Buchholz relay", "differential relay", "distance relay", "IDMT relay"], 3,
  "==IDMT overcurrent relays== give backup protection for through faults and overloads. Differential: internal faults; Buchholz: incipient internal faults in oil-filled units.", sec=S)
P("Match the boundary conditions with the faults:\n(a) V_{a} = 0; I_{b} = I_{c} = 0\n(b) I_{a} = 0; I_{b} + I_{c} = 0; V_{b} = V_{c}\n(c) I_{a} = 0; V_{b} = 0; V_{c} = 0\n(d) I_{a} + I_{b} + I_{c} = 0; V_{a} = V_{b} = V_{c} = 0\n1. three phase fault 2. LL fault 3. LG fault 4. LLG fault",
  ["3 2 4 1", "1 2 3 4", "4 3 2 1", "2 1 4 3"], 0,
  "(a) single line-to-ground → 3; (b) line-to-line → 2; (c) double line-to-ground → 4; (d) symmetrical 3φ → 1 → ==3 2 4 1==.", sec=S)
P("The Ferranti effect on long overhead lines is experienced when the line is",
  ["lightly loaded", "on full load at upf", "on full load at 0.8 pf lag", "all the above"], 0,
  "At ==no load / light load== the line charging current through the series inductance makes V_{R} > V_{S}.", sec=S)
P("The following sequence currents were recorded in a power system under a fault condition: I_{positive} = j1.653 pu, I_{negative} = −j0.5 pu, I_{zero} = −j1.153 pu. The fault is a",
  ["line to ground fault", "three phase fault", "line to line to ground fault", "line to line fault"], 2,
  "I_{1} = −(I_{2} + I_{0}): j1.653 = −(−j0.5 − j1.153) ✓, and all three exist with I_{2} ≠ I_{0} → ==LLG fault== (sequence networks in parallel).\n• LG: I_{1} = I_{2} = I_{0}; LL: I_{1} = −I_{2}, I_{0} = 0; 3φ: only I_{1}.", sec=S)
P("In a power system, the maximum number of buses are",
  ["PV buses", "slack buses", "PQ buses", "either PV or PQ buses"], 2,
  "Most buses are ==load (PQ) buses== (≈ 80 %). PV = generator buses; only one slack bus.", sec=S)
P("A 50 Hz four-pole alternator rated 20 MVA, 13.2 kV has an inertia constant H = 9.0 kW-s/kVA. Determine the kinetic energy stored in the rotor at synchronous speed.",
  ["180 MJ", "170 MJ", "160 MJ", "150 MJ"], 0,
  "KE = GH = 20 MVA × 9 = ==180 MJ== (the paper prints “mVA” for MVA). M = GH/(180f) = 0.02 MJ-s/elec. deg.", sec=S)
P("The percentage bias of generator (differential) protection lies between",
  ["15 % to 30 %", "50 % to 60 %", "80 % to 90 %", "45 % to 75 %"], 0,
  "As per the key, ==15 %–30 %==. The bias (restraint) slope makes the relay less sensitive to CT mismatch and saturation on heavy through-faults. Books quote from 5–10 % for generators up to 15–40 % for transformers.", sec=S)
P("The minimum short circuit current according to Indian standard specifications is",
  ["≥ I_{setting}", "≥ 1.5 I_{setting}", "≥ 1.3 I_{setting}", "≥ 2 I_{setting}"], 2,
  "As per the key, the minimum fault current should be at least ==1.3 times the relay setting==, so that the relay operates reliably (the plug setting multiplier is above 1.3).", sec=S)
# Q74 skipped: same question as 2024 Paper I Q75.
S = MI
P("______ gives continuous measurement and recording of real power, apparent power, voltage, current and power factor.",
  ["synergy meter", "multimeter", "electrodynamic wattmeter", "power analyser"], 3,
  "A ==power (quality) analyser== logs V, I, W, VA, VAR, pf, harmonics and THD continuously.", sec=S)

S = PS
P("The inductance (per unit length) of a power transmission line increases with",
  ["increase in diameter of the conductor", "decrease in line length", "increase in line length", "increase in spacing between the phase conductors"], 3,
  "L = 2 × 10^{−7} ln(D/r′) H/m → ==grows with spacing D==, falls with conductor radius. (Total inductance also rises with length, but the question refers to the line constant per km.)", sec=S)
P("Identify the key characteristic of a deregulated power system from the following.",
  ["government controls all aspects of the electricity market", "separation of generation, transmission and distribution functions", "a single, vertically integrated utility company", "fixed electricity prices set by the government"], 1,
  "Deregulation (restructuring) ==unbundles generation, transmission and distribution== and brings in competition, open access and market prices. A, C and D describe a regulated (vertically integrated) utility.", sec=S)
P("In an (inverse) overcurrent relay, the time of operation is inversely proportional to",
  ["the square of the current", "the square of the voltage", "the frequency", "the voltage"], 0,
  "As per the key, ==the square of the current== — the induction-disc torque ∝ I^{2}, so the time ∝ 1/I^{2} (the extremely inverse curve follows t ∝ 1/I^{2} most closely). Standard IDMT: t = 0.14 TMS/(PSM^{0.02} − 1).", sec=S)
P("Steady-state stability refers to the ability of a power system to",
  ["withstand sudden, large disturbances", "return to a stable operating point after a small disturbance", "maintain synchronism during a fault condition", "maintain voltage and frequency within acceptable limits during normal operating conditions"], 1,
  "==Steady-state (small-signal) stability==: after a small, slow change in load the machines return to a stable operating point. Limit P_{max} = EV/X.\n• Large disturbances (faults, sudden loss of a line) → transient stability.\nNote: the copy's tick is on (D), which describes voltage and frequency regulation, not stability.", sec=S)
P("For systems below 400 kV, the circuit breaker is designed to withstand ______ above the normal system voltage.",
  ["10 %", "15 %", "20 %", "40 %"], 0,
  "Rated (highest system) voltage ≈ ==10 % above nominal== — e.g. 132 → 145 kV, 220 → 245 kV. For 400 kV and above it is 5 % (400 → 420 kV).", sec=S)
P("A transmission line has 0.4 pu impedance on a base of 132 kV, 100 MVA. On a base of 220 kV, 50 MVA, it will have a per unit impedance of",
  ["0.4 × (50/100) × (220/132)^{2}", "0.4 × (50/100) × (132/220)^{2}", "0.4 × (100/50) × (220/132)^{2}", "0.4 × (100/50) × (132/220)^{2}"], 1,
  "Z_{pu,new} = Z_{pu,old} × (MVA_{new}/MVA_{old}) × (kV_{old}/kV_{new})^{2} = ==0.4 × (50/100) × (132/220)^{2}== = 0.072 pu.", sec=S)
P("The voltage drop produced by an inductive load can be reduced (by series compensation) particularly when the line has a",
  ["high X_{C}/X_{L} ratio", "high X/R ratio", "low X_{C}/X_{L} ratio", "low X/R ratio"], 1,
  "Drop ≈ I(R cos φ + X sin φ). A series capacitor cancels X, so it helps most when the line has a ==high X/R ratio== (and lagging load).", sec=S)
P("If δ is the dielectric loss angle of a cable, its power factor is",
  ["sin δ", "cos δ", "independent of δ", "tan δ"], 0,
  "pf angle φ = 90° − δ → cos φ = ==sin δ== (≈ tan δ ≈ δ for small δ). Dielectric loss = ωCV^{2} tan δ.", sec=S)
P("The complete fission of 1 kg of uranium (U^{235}) can produce as much energy as can be produced by burning",
  ["450 tons of high grade coal", "950 tons of high grade coal", "4500 tons of high grade coal", "9000 tons of high grade coal"], 2,
  "Textbook figure: 1 kg U-235 ≈ ==4500 tonnes of high grade coal== (≈ 2 × 10^{7} kWh). That is why fuel transport cost is tiny for nuclear plants.", sec=S)
P("In hydro power plants, the turbine that has specific speeds varying from 50 rpm to 300 rpm is the",
  ["single jet Pelton turbine", "double jet Pelton turbine", "Francis turbine", "Kaplan turbine"], 2,
  "Specific speed N_{s}: Pelton 10–35 (single jet) / up to 50 (multi-jet); ==Francis ≈ 50–300==; Kaplan/propeller 300–1000.", sec=S)
P("In HVDC transmission, the bridge rectifier output voltage after taking into account grid control and overlap is V_{d} = V_{0} cos α − 3X_{c}I_{d}/π. In this equation, the voltage drop 3X_{c}I_{d}/π represents a drop due to",
  ["ohmic resistance of the rectifier transformer", "ohmic resistance of the thyristors", "leakage reactance of the transformer", "commutation of the rectifier"], 3,
  "3X_{c}I_{d}/π is the ==commutation (overlap) drop== — X_{c} is the commutating reactance (mainly the transformer leakage reactance), but it is not a real power loss.", sec=S)
# Q87 skipped: same question as 2025 Q15.
# Q88 skipped: same question as 2025 Q40.
P("Match the passive compensators with their purpose:\n(a) series inductor (b) series capacitor (c) shunt inductor (d) shunt capacitor\n1. to improve the voltage profile 2. to reduce over voltage 3. to increase the power transfer capability of a line 4. to reduce the fault current in a line",
  ["1 2 3 4", "4 3 2 1", "1 3 2 4", "1 4 2 3"], 1,
  "Series reactor → limits fault current (4); series capacitor → cuts X, more power transfer (3); shunt reactor → absorbs charging VAR, cuts Ferranti over-voltage (2); shunt capacitor → supplies VAR, lifts voltage (1) → ==4 3 2 1==.", sec=S)
P("Calculate the thermal efficiency of a steam power station having a maximum demand of 25 MW, load factor 0.4, coal consumption 0.88 kg/kWh, boiler efficiency 85 %, turbine efficiency 90 % and price of coal Rs. 55/tonne.",
  ["62.35 %", "76.5 %", "71.5 %", "70.2 %"], 1,
  "As per the key, thermal efficiency is taken as boiler efficiency × turbine efficiency = 0.85 × 0.90 = ==76.5 %==. (The other data — demand, load factor, coal rate and price — are for the cost part of the original problem.)", sec=S)
P("Let R be the resistance of each conductor in a DC 2-wire, midpoint earthed transmission system. Find the copper loss in the system to transmit power P (V = voltage of each conductor to earth).",
  ["(P^{2}/2V^{2})R", "2(P/V)^{2}R", "(P^{2}/V^{2})R", "4(P/V)^{2}R"], 0,
  "Voltage between conductors = 2V → I = P/2V. Loss = 2I^{2}R = 2 × P^{2}R/4V^{2} = ==P^{2}R/(2V^{2})==. (The paper prints the R as a power — a misprint.)", sec=S)
P("Among the following, the most relevant information needed to specify the real power P at the PV buses in a load flow analysis is the",
  ["rated power output of the generator", "rated voltage of the generator", "solution of economic load dispatch", "base power of the generator"], 2,
  "The scheduled P of each generator bus comes from the ==economic load dispatch== (or unit commitment); |V| is set by the AVR.", sec=S)
P("Match the types of cables with their voltage levels:\n(a) low tension cables (b) high tension cables (c) extra high tension cables (d) super tension cables\n1. 33 kV to 66 kV 2. 22 kV to 33 kV 3. up to 11,000 V 4. up to 1000 V",
  ["4 3 2 1", "4 3 1 2", "3 4 1 2", "3 2 1 4"], 1,
  "LT up to 1 kV (4); HT up to 11 kV (3); super tension 22–33 kV (2); extra high tension 33–66 kV (1); extra super voltage above 132 kV → ==4 3 1 2==.", sec=S)
P("Match List I with List II:\n(a) Graetz bridge converter (b) series compensation (c) sag templates (d) grading ring\n1. EHV/UHV AC transmission 2. HVDC transmission 3. insulators 4. tower location",
  ["2 1 3 4", "1 2 4 3", "2 1 4 3", "1 2 3 4"], 2,
  "Graetz 6-pulse bridge → HVDC (2); series capacitors → long EHV AC lines (1); sag template → locating towers on the profile (4); grading ring → equalises voltage across insulator discs (3) → ==2 1 4 3==.", sec=S)
P("The capacitance of a 3 core cable between any two conductors with the sheath earthed is 2 μF. The capacitance per phase will be",
  ["1 μF", "4 μF", "0.667 μF", "1.414 μF"], 1,
  "Between two cores (third core and sheath earthed, as measured): C = C_{N}/2 → C_{N} (per phase to neutral) = 2 × 2 = ==4 μF==.", sec=S)

S = EMF
P("The relation between the electric field vector E, displacement vector D and polarization vector P is",
  ["D = E + P", "D = P/E", "D = ε_{0}E + P", "D = ε_{0}(E + P)"], 2,
  "==D = ε_{0}E + P==, with P = ε_{0}χ_{e}E → D = ε_{0}ε_{r}E.", sec=S)
# Q97 skipped: same question as 2025 Q75.
P("The total force on any closed circuit carrying current in a uniform magnetic field is",
  ["one", "zero", "the magnetic flux density", "the magnetic field intensity"], 1,
  "F = I∮dl × B = I(∮dl) × B and ∮dl = 0 → net force ==zero== (a torque can still act).", sec=S)
P("The unit of self-inductance is",
  ["weber/ampere", "henry", "volt-second/ampere", "all the above"], 3,
  "L = NΦ/I (Wb/A) = V/(di/dt) (V s/A) = ==henry — all are equal==.", sec=S)
P("A circular coil has a radius of 0.1 m and 50 turns. The magnetic induction at the centre of the coil when a current of 0.1 A flows in it will be",
  ["3.14 × 10^{−4} T", "3.14 × 10^{−5} T", "2.81 × 10^{−6} T", "1.57 × 10^{−3} T"], 1,
  "B = μ_{0}NI/2r = 4π × 10^{−7} × 50 × 0.1/0.2 = ==3.14 × 10^{−5} T==.", sec=S)
P("A solenoid having an air core, 10 cm long, has 100 turns and an area of cross section of 5 cm^{2}. Find the self inductance of the solenoid.",
  ["42.8 μH", "62.8 μH", "32.8 μH", "52.8 μH"], 1,
  "L = μ_{0}N^{2}A/l = 4π × 10^{−7} × 10^{4} × 5 × 10^{−4}/0.1 = ==62.8 μH==.", sec=S)
P("An air-core toroid with 500 turns, a cross sectional area of 6 cm^{2} and a mean radius of 15 cm has a reluctance of",
  ["1.6 × 10^{−6} At/Wb", "1.25 × 10^{9} At/Wb", "2.67 × 10^{3} At/Wb", "1.59 × 10^{4} At/Wb"], 1,
  "S = l/(μ_{0}A) = (2π × 0.15)/(4π × 10^{−7} × 6 × 10^{−4}) = 0.942/(7.54 × 10^{−10}) = ==1.25 × 10^{9} At/Wb==. (Turns do not affect reluctance.)", sec=S)
P("In Biot-Savart's law, the magnetic field intensity is proportional to ______, where R is the distance.",
  ["R^{2}", "1/R^{2}", "R", "1/R"], 1,
  "dH = I dl sin θ/(4πR^{2}) → ==1/R^{2}== (inverse square law, like Coulomb's law). For an infinite straight wire the total H = I/2πR.", sec=S)
P("Air-core transformers are ______ coupled.",
  ["perfectly", "loosely", "tightly", "weightlessly"], 1,
  "No iron to guide the flux → large leakage, k much less than 1 → ==loosely coupled== (used at RF).", sec=S)
P("The magnetic field intensity due to an infinite sheet of current density K is",
  ["−½ K × a_{n}", "½ K × a_{n}", "zero", "K × a_{n}"], 1,
  "==H = ½ K × a_{n}==, a_{n} = unit normal from the sheet to the point; independent of distance.", sec=S)
P("A particle of charge 4 × 10^{−9} C is acted upon by a downward force of 9.6 × 10^{−9} N in an electric field. The strength of the electric field is",
  ["2.4 N", "2.4 N/C", "3.2 N", "3.2 N/C"], 1,
  "E = F/q = 9.6/4 = ==2.4 N/C== (units N/C = V/m).", sec=S)
P("If k is the dielectric constant, ε the permittivity of a medium and ε_{0} the permittivity of vacuum, then",
  ["ε_{0} = kε", "ε_{0} = ε/k", "εε_{0}k = 1", "ε = kε_{0}^{2}"], 1,
  "ε = kε_{0} → ==ε_{0} = ε/k==.", sec=S)
P("The capacitance of a parallel plate capacitor with d = 1 m and area 0.8 m^{2} is",
  ["0.8ε_{0}", "0.4ε_{0}", "0.8/ε_{0}", "0.4/ε_{0}"], 0,
  "C = ε_{0}A/d = ==0.8ε_{0}==.", sec=S)
P("Six charges, each +Q, are placed at the corners of a regular hexagon of side a. The electric field at the centre of the hexagon is",
  ["(1/4πε_{0})(6Q/a^{2})", "(1/4πε_{0})(Q/a^{2})", "(1/4πε_{0})(6Q^{2}/a)", "zero"], 3,
  "Opposite corners give equal and opposite fields → ==E = 0== by symmetry. (The potential is not zero: V = 6Q/4πε_{0}a.)", sec=S)
P("Materials are classified as dielectrics if the conductivity σ and relative permittivity ε_{r} are",
  ["σ ≫ 1, ε_{r} = 1", "σ ≪ 1, ε_{r} ≥ 1", "σ ≫ 1, ε_{r} ≤ 1", "σ ≫ 1, ε_{r} > 1"], 1,
  "Dielectric (insulator): ==very low σ, ε_{r} ≥ 1==. Good conductors have σ ≫ ωε.", sec=S)
P("The potential difference between X(2, 1, 1) and Y(1, 2, 3) if the electric field intensity is E = (x a_{x} + y a_{y} + z a_{z}) V/m will be",
  ["+1 V", "−4 V", "+4 V", "−5 V"], 2,
  "E = −∇V → V = −(x^{2} + y^{2} + z^{2})/2.\nV_{X} = −6/2 = −3 V; V_{Y} = −14/2 = −7 V → V_{XY} = V_{X} − V_{Y} = ==+4 V==.", sec=S)
P("A spherical capacitor is formed of two concentric spherical conducting shells of inner radius a and outer radius b. The capacitance of an isolated spherical conductor, obtained by letting the outer radius become infinitely large, will be",
  ["4πεa", "2πεa", "πεa", "(π/2)εa"], 0,
  "C = 4πεab/(b − a) → as b → ∞, ==C = 4πεa==. (Earth: ≈ 711 μF.)", sec=S)
P("Gauss's law is a result of the proper application of the",
  ["divergence theorem to Coulomb's law", "divergence theorem to Maxwell's law", "Stokes theorem to Coulomb's law", "Stokes theorem to Maxwell's law"], 0,
  "As per the key, ==divergence theorem applied to Coulomb's law==: from Coulomb's field one gets ∮D·dS = Q, and the divergence theorem turns it into ∇·D = ρ_{v}.", sec=S)
P("The normal component of D is ______ across the interface with no free charges at a dielectric–dielectric boundary.",
  ["infinite", "continuous", "discontinuous", "zero"], 1,
  "D_{1n} − D_{2n} = ρ_{s} = 0 → D_{n} ==continuous==; also E_{t} is continuous. (E_{n} and D_{t} jump.)", sec=S)
P("Consider a parallel plate capacitor with plates separated by a distance d. The capacitance can be increased by placing the two plates",
  ["far away from each other", "closer together", "in series", "in parallel"], 1,
  "C = εA/d → smaller d → ==closer together==.", sec=S)

S = AD
P("In a digital IC family, the propagation delay is 10 ns with an average power dissipation of 2 mW. Its speed–power product is",
  ["20 pJ", "1/20 pJ", "5 μJ", "1/5 μJ"], 0,
  "SPP = t_{pd} × P = 10 ns × 2 mW = ==20 pJ== (figure of merit — lower is better).", sec=S)
P("A Schottky TTL gate is faster than a TTL gate because",
  ["the Schottky diode resistance is small", "a Schottky diode between base and collector keeps the transistor out of saturation", "a Schottky diode between base and emitter helps it enter saturation", "the Schottky transistor has low power dissipation"], 1,
  "A Schottky diode clamped across ==base–collector stops deep saturation== → no stored-charge delay (t_{pd} ≈ 3 ns).", sec=S)
P("Which of the following statements are true with respect to ECL gates?\n(i) wired logic is possible\n(ii) it is current-mode logic\n(iii) it has lower power dissipation than CMOS",
  ["(ii) only", "(i) and (ii)", "(i) only", "(i), (ii) and (iii)"], 1,
  "ECL: non-saturating ==current-mode logic, fastest; wired-OR possible== (emitter-follower outputs). Its power is HIGH — (iii) is false.", sec=S)
P("The minimum number of flip-flops required to design a MOD-10 counter is",
  ["3", "10", "4", "5"], 2,
  "2^{n} ≥ 10 → ==n = 4== (decade counter). A ring counter would need 10, a Johnson counter 5.", sec=S)
P("Identify the option that is not a sequential circuit.",
  ["J-K flip flop", "counter", "full adder", "shift register"], 2,
  "A ==full adder== is combinational — output depends only on present inputs, no memory.", sec=S)
P("In a voltage controlled oscillator (of a PLL), the input signal frequency f_{s} = 20 kHz, the free running frequency f_{0} = 21 kHz and the voltage-to-frequency conversion factor K_{v} = 4 kHz/V. Find the change in the dc control voltage V_{c} during lock.",
  ["0.4 V", "0.25 V", "0.1 V", "0 V"], 1,
  "ΔV_{c} = (f_{s} − f_{0})/K_{v} = (20 − 21)/4 = −0.25 V → magnitude ==0.25 V==. (The paper prints f_{0} in kHz/V — a misprint for kHz.)", sec=S)
P("A programmable logic array (PLA) consists of two-level ______ circuits on a single chip.",
  ["AND-NAND", "OR-NOR", "AND-OR", "NAND-NOR"], 2,
  "PLA = programmable ==AND array followed by a programmable OR array== → sum-of-products.", sec=S)
P("In Boolean algebra, the Boolean function x(x̄ + y) is equal to",
  ["xy", "x + y", "x̄y", "y"], 0,
  "x x̄ + xy = 0 + xy = ==xy==. (Dual: x + x̄y = x + y.)", sec=S)
P("Crossover distortion occurs only in a ______ amplifier.",
  ["class A", "class B", "class AB", "push-pull"], 3,
  "Crossover distortion appears in a ==(class B) push-pull== stage: near zero crossing neither transistor conducts until V_{BE} ≈ 0.7 V. Class AB biasing removes it; class A never has it.\n• As per the key the answer is “push-pull” — remember it as class B push-pull.", sec=S)
P("A complementary symmetry push pull amplifier is operated with V_{CC} = ±10 V and delivers power to a load R_{L} = 5 Ω. The maximum power output will be",
  ["50 W", "10 W", "2 W", "25 W"], 1,
  "P_{o,max} = V_{CC}^{2}/(2R_{L}) = 100/10 = ==10 W== (η_{max} = 78.5 %).", sec=S)
P("For single phase diode rectifiers, the TUF of a bridge rectifier is",
  ["0.812", "0.482", "0.286", "1.11"], 0,
  "TUF: half wave 0.287, centre tap 0.693 (average), ==bridge 0.812==. 0.482 is the full-wave ripple factor; 1.11 the form factor.", sec=S)
P("Determine the dynamic resistance with a forward current of 70 mA and a forward voltage of 0.025 V.",
  ["0.357 Ω", "0.37 Ω", "0.38 Ω", "0.24 Ω"], 0,
  "As per the data, r = ΔV/ΔI = 0.025/0.070 = ==0.357 Ω==. (r_{d} = V_{T}/I with V_{T} = 25 mV gives the same.)", sec=S)
P("For the photodiode shown, assume the quantum efficiency is 1. The junction area is 10^{−2} cm^{2} and the incident photon flux is 5 × 10^{17} cm^{−2}/s. Calculate the photo current (charge of electron 1.6 × 10^{−19} C).",
  ["1.25 mA", "0.5 mA", "0.16 mA", "0.8 mA"], 3,
  "I_{ph} = η q Φ A = 1 × 1.6 × 10^{−19} × 5 × 10^{17} × 10^{−2} = ==0.8 mA==.", fig=(43, 150, 300, 650, 490), sec=S)
P("In a diode under forward bias, the minority carrier densities at the edges of the space charge region have a ______ relation with the applied bias.",
  ["linear", "quadratic", "logarithmic", "exponential"], 3,
  "Law of the junction: p_{n}(edge) = p_{n0} e^{V/V_{T}} → ==exponential== (hence I = I_{s}(e^{V/ηV_{T}} − 1)).", sec=S)
# Q130 skipped: same question as 2019 Q64.
S = EC
P("Three loads with impedances Z_{1}, Z_{2} and Z_{3} are connected in parallel to an ac source of 120 V. The false statement is",
  ["P_{total} = P_{1} + P_{2} + P_{3}", "Q_{total} = Q_{1} + Q_{2} + Q_{3}", "S_{total} = S_{1} + S_{2} + S_{3}", "Z_{total} = Z_{1} + Z_{2} + Z_{3}"], 3,
  "Powers (P, Q and complex S) always add. In parallel, ==1/Z_{total} = 1/Z_{1} + 1/Z_{2} + 1/Z_{3}== — so D is false.", sec=S)
P("The current in the neutral wire of a balanced three phase, four wire, star connected load is",
  ["√3 times the current in each phase", "3 times the current in each phase", "zero", "√2 times the current in each phase"], 2,
  "Balanced: I_{N} = I_{R} + I_{Y} + I_{B} = ==0== (three equal phasors 120° apart).", sec=S)
# Q133 skipped: same question as 2022 Q193.
P("In a certain series RC circuit, the true power is 2 W and the reactive power is 3.5 VAR. What is the apparent power?",
  ["3.5 VA", "3 VA", "9 VA", "4.03 VA"], 3,
  "S = √(P^{2} + Q^{2}) = √(4 + 12.25) = ==4.03 VA== (pf = 0.496 leading).", sec=S)
P("Choose the condition for a two port network to be reciprocal.",
  ["Z_{12} = Z_{22}", "Z_{11} = Z_{22}", "Z_{12} = Z_{21}", "Z_{11} = Z_{12}"], 2,
  "Reciprocal: ==Z_{12} = Z_{21}== (Y_{12} = Y_{21}, AD − BC = 1, h_{12} = −h_{21}). Symmetrical: Z_{11} = Z_{22}.", sec=S)
P("An impedance Z connected to a 100 V, 25 Hz supply draws 1 A, while the same circuit draws 0.5 A when the applied voltage is 100 V at 50 Hz. At what frequency will the circuit impedance be half of that at 25 Hz?",
  ["12.5 Hz", "25 Hz", "50 Hz", "37.5 Hz"], 0,
  "|Z| = 100 Ω at 25 Hz and 200 Ω at 50 Hz. R^{2} + X^{2} = 10^{4}, R^{2} + 4X^{2} = 4 × 10^{4} → X = 100 Ω, R = 0 → a pure inductor, |Z| ∝ f.\nHalf impedance (50 Ω) → ==12.5 Hz==.", sec=S)
P("In a balanced star connected system, the phase angle difference between the line voltage and the phase voltage is",
  ["120°", "90°", "60°", "30°"], 3,
  "V_{L} = √3 V_{ph} and V_{L} leads its phase voltage by ==30°==.", sec=S)
P("The input current to a 3 phase step down transformer connected to an 11 kV supply system is 14 A. Calculate the secondary line voltage for a star–star connection if the phase turns ratio is 44.",
  ["195 V", "200 V", "228 V", "250 V"], 3,
  "Star–star: line ratio = phase ratio → V_{2L} = 11000/44 = ==250 V==. (Secondary line current = 14 × 44 = 616 A.)", sec=S)
P("If a two port network is symmetrical, which of the following is true for the Z-parameters?",
  ["Z_{11} = Z_{22}", "Z_{12} = Z_{21}", "Z_{11} = Z_{12}", "Z_{21} = Z_{22}"], 0,
  "Symmetrical: ==Z_{11} = Z_{22}== (A = D in ABCD; h-parameters Δh = 1).", sec=S)
P("A sinusoidal voltage source V_{ref} = 110 V delivers power to an impedance Z = 10 + j8 Ω. Find the power factor.",
  ["0.65", "0.91", "0.7", "0.78"], 3,
  "pf = R/|Z| = 10/√164 = 10/12.81 = ==0.78 lagging==. (P = I^{2}R = (110/12.81)^{2} × 10 ≈ 738 W.)", sec=S)
P("In a three-phase unbalanced star-connected (four-wire) system, the vector sum of the currents in the three lines is",
  ["zero", "three times the current in each phase", "√3 times the current in each phase", "not zero"], 3,
  "With unbalanced loads the line currents do not cancel; their sum flows in the neutral → ==not zero==.\n• In a 3-wire star (no neutral) KCL forces the sum to zero, and the neutral point shifts instead.", sec=S)
P("At a certain current, the energy stored in an iron cored coil is 2000 J and its copper loss is 2000 W. The time constant is",
  ["1.0 s", "2.0 s", "0.25 s", "0.50 s"], 1,
  "τ = L/R = (2 × ½LI^{2})/(I^{2}R) = 2 × 2000/2000 = ==2 s==.", sec=S)
P("In electric signals, a signal that exhibits a distinct pattern and repeats at regular intervals is referred to as a",
  ["periodic signal", "non periodic signal", "dependent signal", "independent signal"], 0,
  "x(t) = x(t + T) for all t → ==periodic==; T = fundamental period.", sec=S)
P("If R_{1} = 1 Ω, R_{2} = 2 Ω and R_{3} = 3 Ω, with R_{2} and R_{3} in parallel and the combination in series with R_{1}, the total resistance will be",
  ["5 Ω", "2 Ω", "3 Ω", "2.2 Ω"], 3,
  "R = 1 + (2 × 3)/(2 + 3) = 1 + 1.2 = ==2.2 Ω==.", sec=S)
P("Norton's equivalent circuit consists of a",
  ["voltage source in parallel with a resistance", "voltage source in series with a resistance", "current source in series with a resistance", "current source in parallel with a resistance"], 3,
  "Norton: ==I_{N} (short-circuit current) in parallel with R_{N}== = R_{Th}. Thevenin: V_{oc} in series with R_{Th}.", sec=S)
P("In Thevenin's theorem, the Thevenin voltage is called the",
  ["short circuit voltage", "open circuit voltage", "both short circuit and open circuit voltages", "neither open circuit nor short circuit voltage"], 1,
  "V_{Th} = ==open-circuit voltage== across the load terminals.", sec=S)
P("A voltage of 100 V D.C. is applied across two capacitors in series having capacitances of 100 μF and 25 μF. Calculate the voltage drop across each capacitor.",
  ["V_{C1} = 30 V and V_{C2} = 70 V", "V_{C1} = 20 V and V_{C2} = 80 V", "V_{C1} = 40 V and V_{C2} = 60 V", "V_{C1} = 80 V and V_{C2} = 20 V"], 1,
  "Series: same charge, V ∝ 1/C. V_{1} = 100 × 25/125 = ==20 V==; V_{2} = 100 × 100/125 = ==80 V==.", sec=S)
P("The current through the 5 kΩ resistance in the circuit shown is",
  ["0 mA", "2 mA", "5 mA", "3 mA"], 0,
  "Each side of the bridge has 2 kΩ in series with 2 kΩ, so both midpoints sit at 5 V → the bridge is ==balanced → 0 mA== in the 5 kΩ (2/2 = 2/2).", fig=(49, 240, 195, 640, 428), sec=S)
P("The time constant of the RC circuit shown is",
  ["4 ms", "40 ms", "0.25 ms", "25 ms"], 1,
  "R seen by C (source shorted) = 30 ∥ 60 = 20 Ω → τ = 20 × 0.002 = ==40 ms==.", fig=(49, 110, 590, 620, 802), sec=S)
P("The superposition theorem is valid only for\n(i) non-linear circuits (ii) linear circuits (iii) bilateral circuits (iv) integrated circuits",
  ["(i) and (iii) only", "(ii) only", "(i) and (ii) only", "(iii) and (iv) only"], 1,
  "Superposition needs ==linearity== (additivity + homogeneity). It does not hold for power, which is not linear in current.", sec=S)
P("A 100 Ω resistance is switched directly across a 10 V battery. What is the current through the resistor, and how much is the power loss?",
  ["I = 1 A, power loss = 5 W", "I = 0.1 A, power loss = 1 W", "I = 1.1 A, power loss = 0.1 W", "I = 0.5 A, power loss = 2 W"], 1,
  "I = 10/100 = ==0.1 A==; P = VI = ==1 W==.", sec=S)
P("A network whose behaviour is different for different directions of the current flowing through its components is referred to as a",
  ["multilateral network", "bilateral network", "passive network", "unilateral network"], 3,
  "==Unilateral== (diode, transistor). Bilateral: same behaviour in both directions (R, L, C).", sec=S)
P("The unfavourable condition for a balanced three phase star connected system is",
  ["|V_{an}| = |V_{bn}| = |V_{cn}|", "I_{an} + I_{bn} + I_{cn} = 0", "V_{an} + V_{bn} + V_{cn} = 0", "load impedances are different in each phase"], 3,
  "Balance needs equal impedances in all phases; ==different phase impedances make the load unbalanced==.", sec=S)
P("Find the voltage V_{ab} in the network shown.",
  ["−3 V", "−5 V", "+5 V", "+3 V"], 0,
  "The x–y branch (5 V source + 10 Ω) joins the two meshes at one point only, so it carries no current.\nLeft mesh: I_{1} = 2 A, which drops 10 V across the top 5 Ω → V_{a} = V_{x} − 10.\nRight mesh: I_{2} = 30/(6 + 4) = 3 A → V_{yb} = 4 × 3 = 12 V.\nKVL a → x → y → b: V_{ab} = −10 − 5 + 12 = ==−3 V== (the 5 V source raises y above x).", fig=(51, 200, 456, 700, 676), sec=S)
P("In an inductive circuit the current ______ and in a capacitive circuit the current ______ the supply voltage.",
  ["leads, lags", "lags, lags", "lags, leads", "leads, leads"], 2,
  "CIVIL: in C, I leads V; V leads I in L → ==lags, leads==.", sec=S)

S = DP
P("In an amplitude modulated system, the total power radiated is 400 W and the power of the carrier is 600 W. Calculate the modulation index.",
  ["1", "0.5", "0.66", "0.9"], 2,
  "As per the key, ==0.66==.\n• Note: as printed, the data cannot be right — total AM power P_{t} = P_{c}(1 + m^{2}/2) is always MORE than the carrier power. Learn the method: m = √[2(P_{t}/P_{c} − 1)]; e.g. P_{t} = 600 W, P_{c} = 400 W gives m = 1.", sec=S)
P("______ code has at least one logic level transition per bit period and often has two transitions.",
  ["Bi-phase-L", "NRZ-L", "RZ-L", "JNZ-L"], 0,
  "==Bi-phase (Manchester)==: a transition in the middle of every bit, plus one at the start when bits repeat → self-clocking, no dc.", sec=S)

S = MI
P("A programmable logic controller operates on which of the following signals?",
  ["analog", "digital", "impulse", "frequency"], 1,
  "A PLC is basically a ==digital== (on/off, ladder logic) controller; analog signals enter through A/D modules.", sec=S)
P("A pitot tube is used to measure the velocity of flow of water of density 1000 kg/m^{3}. Determine the velocity of flow at the head of the pitot tube if the differential pressure between the outlets is 10 kN/m^{2}.",
  ["2.25 m/s", "4.47 m/s", "10 m/s", "6.5 m/s"], 1,
  "v = √(2Δp/ρ) = √(2 × 10^{4}/1000) = √20 = ==4.47 m/s==.", sec=S)
P("The internal resistance of an (series type) ohmmeter can be estimated from the",
  ["zero deflection", "full scale deflection", "half scale deflection", "quarter deflection"], 2,
  "When R_{x} equals the internal resistance, the current halves → ==half-scale deflection== marks R_{h} = internal resistance.", sec=S)
P("A pulse generator generating a square wave has a duty cycle of",
  ["25 %", "50 %", "75 %", "40 %"], 1,
  "Square wave: ON time = OFF time → ==50 %==.", sec=S)
P("The liquid used in LCDs is",
  ["nematic", "tantalum", "oil", "electrolytic"], 0,
  "LCDs use ==nematic liquid crystals== (twisted nematic, TN).", sec=S)
P("The turn off time of an LCD is of the order of",
  ["1 s", "1 ms", "10 ms", "10 ns"], 2,
  "LCDs are slow — as per the key ==tens of ms== (turn-on ≈ few ms, turn-off ≈ 10–100 ms). LEDs switch in ns.", sec=S)
P("Sphere gaps are used for the measurement of the",
  ["instantaneous value of voltage", "r.m.s value of voltage", "peak value of voltage", "average value of voltage"], 2,
  "Sphere gap breakdown depends on the ==peak voltage== — used for HV ac, dc and impulse peaks.", sec=S)
P("A spectrum analyzer is used to display the",
  ["frequency band spectrum", "amplitude", "time", "phase"], 0,
  "Spectrum analyser: amplitude versus ==frequency== (frequency domain). A CRO displays amplitude versus time.", sec=S)
P("A D'Arsonval movement is a",
  ["taut band", "permanent magnet moving coil (PMMC)", "electrodynamometer", "moving iron type"], 1,
  "D'Arsonval galvanometer movement = ==PMMC==.", sec=S)
P("The relation between the angular deflection of the pointer from the plane of reference (θ) and the phase angle of the circuit to which a power factor meter is connected (φ) is",
  ["θ = φ", "θ = 30° − φ", "θ = 30° + φ", "θ = φ/2"], 0,
  "In an electrodynamometer pf meter the moving system settles where ==θ = φ== — the scale reads cos φ directly.", sec=S)
P("The difference between the expected value of the variable and the measured variable is termed the",
  ["absolute error", "random error", "instrumental error", "gross error"], 0,
  "e = Y_{n} − X_{n} = ==absolute error==; relative error = e/Y_{n}.", sec=S)
P("The ratio of the desired signal to the unwanted noise is called the",
  ["relative error", "percentage error", "noise to signal ratio", "signal to noise ratio"], 3,
  "==SNR = P_{signal}/P_{noise}== (often in dB = 10 log).", sec=S)
P("The ratio of transformation in the case of potential transformers",
  ["remains constant irrespective of the power factor of the secondary burden", "increases with increase in power factor of the secondary burden", "decreases with increase in power factor of the secondary burden", "increases with decrease in power factor of the secondary burden"], 3,
  "As per the key, the actual ratio of a PT ==increases as the burden power factor decreases== (the burden current drop adds more in phase with the voltage). PT errors depend on burden VA and pf.", sec=S)
P("Identify the bridge used to measure frequency.",
  ["Maxwell's bridge", "Schering bridge", "Anderson bridge", "Wien's bridge"], 3,
  "==Wien bridge==: f = 1/(2π√(R_{1}R_{2}C_{1}C_{2})). Maxwell/Anderson: inductance; Schering: capacitance.", sec=S)
P("A Wheatstone bridge requires a change of 8 Ω in the unknown arm to produce a change in deflection of 4 mm of the galvanometer. Determine its sensitivity.",
  ["32 mm/Ω", "0.5 mm/Ω", "2 mm/Ω", "0.6 mm/Ω"], 1,
  "S = Δθ/ΔR = 4/8 = ==0.5 mm/Ω==.", sec=S)
P("The difference between the best measured value and the true value of the quantity is known as the",
  ["dynamic error", "absolute error", "relative error", "static error"], 3,
  "Static error δA = A_{m} − A_{t} (measured − true). As per the key ==static error== (it is also called the absolute static error). Dynamic error occurs only while the quantity is changing.", sec=S)
P("______ is the closeness with which an instrument reading approaches the true value of the quantity being measured.",
  ["precision", "accuracy", "sensitivity", "resolution"], 1,
  "==Accuracy== = closeness to the TRUE value; precision = closeness of repeated readings to each other.", sec=S)

S = CS
P("In a second order system, the peak overshoot is 100 %. The value of the damping factor is",
  ["0.707", "1.32", "0.132", "0"], 3,
  "M_{p} = e^{−πζ/√(1 − ζ^{2})} = 1 only when ==ζ = 0== (undamped, sustained oscillation).", sec=S)

S = EM
P("The condition for maximum starting torque in a 3φ induction motor is (R_{2} = rotor resistance, X_{2} = rotor reactance, E_{2} = rotor emf, V = supply voltage)",
  ["R_{2} = X_{2}", "core loss = copper loss", "E_{2} = V", "R_{2} = ½X_{2}"], 0,
  "T_{st} ∝ R_{2}/(R_{2}^{2} + X_{2}^{2}) is maximum at ==R_{2} = X_{2}== (standstill reactance), i.e. s_{max T} = 1. (Running maximum torque: s = R_{2}/X_{2}.)", sec=S)
P("In the blocked rotor test of an induction motor, the relation between short-circuit current and voltage is a",
  ["sinusoid", "straight line", "irregular shape", "trapezoid"], 1,
  "At standstill the motor is just a fixed impedance and the flux is low (no saturation) → I_{sc} ∝ V → a ==straight line==.", sec=S)
P("The V-curves of a synchronous motor show the relation between the",
  ["excitation current and back e.m.f.", "field current and p.f.", "d.c. field current and a.c. armature current", "armature current and supply voltage"], 2,
  "V-curve: ==armature current I_{a} versus dc field current I_{f}== at constant load (minimum I_{a} at unity pf). The inverted V-curves plot pf against I_{f}.", sec=S)
P("An induction motor having 8 poles runs at 727.5 rpm. If the supply frequency is 50 Hz, the emf in the rotor will have a frequency of",
  ["1.5 Hz", "48.5 Hz", "2.5 Hz", "51.5 Hz"], 0,
  "N_{s} = 750 rpm; s = 22.5/750 = 0.03 → f_{r} = sf = ==1.5 Hz==.", sec=S)
P("The properties of a linear induction motor depend on",
  ["synchronous speed", "rotor input", "number of poles", "synchronous speed and rotor input"], 3,
  "As per the key, ==both synchronous speed (v_{s} = 2τf) and rotor input==: thrust F = rotor input/v_{s}, just as torque = air-gap power/ω_{s} in a rotary motor.", sec=S)
P("The purpose of the damper winding in a synchronous motor is to",
  ["provide magnetic locking", "suppress rotor oscillations", "develop the necessary starting torque", "both (B) and (C)"], 3,
  "Damper (amortisseur) bars act as a squirrel cage: they ==start the motor as an induction motor AND damp hunting==.", sec=S)
P("The best suited (transformer) connection for a 3-phase, 4-wire service for generators and motors is",
  ["Δ – Δ", "Y – Y", "Δ – Y", "Y – Δ"], 2,
  "==Δ–Y== (step-down): the star secondary gives the neutral for 4-wire service, and the delta primary passes the third-harmonic currents.", sec=S)
P("In an induction motor, the stroboscopic method is used for the measurement of",
  ["speed", "slip", "frequency", "power"], 1,
  "A stroboscope flashing at supply frequency makes the marks appear to rotate slowly at slip speed → direct measurement of ==slip==.", sec=S)
P("Two alternators working in parallel supply the following loads: (1) lighting load of 500 kW, (2) 1000 kW at 0.9 pf lag, (3) 800 kW at 0.8 pf lag, (4) 500 kW at 0.9 pf lead. One alternator supplies 1500 kW at 0.95 lag. The kW output of the other machine will be",
  ["1300", "1000", "2000", "1800"], 0,
  "Total kW = 500 + 1000 + 800 + 500 = 2800 kW → other = 2800 − 1500 = ==1300 kW==. (kVAR is shared separately, by excitation.)", sec=S)
P("An electric train driven by a linear motor moves at 200 km/h when the stator frequency is 100 Hz. Assuming negligible slip, the pole pitch of the linear motor will be",
  ["277.8 mm", "240 mm", "190 mm", "360 mm"], 0,
  "v_{s} = 2τf → τ = (200/3.6)/(2 × 100) = 55.56/200 = ==0.2778 m = 277.8 mm==.", sec=S)
P("A 12 pole, 3 phase alternator driven at 500 rpm supplies power to an 8-pole, 3-phase induction motor. If the slip of the motor at full load is 3 %, the full load speed of the motor will be",
  ["500 rpm", "1500 rpm", "1440 rpm", "727.5 rpm"], 3,
  "f = PN/120 = 12 × 500/120 = 50 Hz → N_{s} = 750 rpm → N = 750 × 0.97 = ==727.5 rpm==.", sec=S)
P("It is never advisable to connect a stationary alternator to live bus-bars because it",
  ["is likely to run as a synchronous motor", "will get short-circuited", "will decrease the bus-bar voltage momentarily", "will disturb the generated e.m.fs of other alternators connected in parallel"], 1,
  "A stationary machine has no emf, so it appears as a ==short circuit== (only its synchronous impedance) across the bus — a huge current flows.", sec=S)
P("A synchronous machine is called a doubly excited machine because",
  ["it can be over excited", "its rotor and stator are both excited", "it has two sets of rotor poles", "it needs twice the normal exciting current"], 1,
  "==AC to the stator (armature) and DC to the rotor (field)== → doubly excited. An induction motor is singly excited.", sec=S)
P("In a DC shunt generator, the generated EMF is directly proportional to the",
  ["load resistance", "pole flux", "number of armature parallel paths", "armature current"], 1,
  "E = PφZN/(60A) → at a given speed, E ∝ ==flux φ==. (E is inversely proportional to the number of parallel paths A.)", sec=S)
P("The back emf in a D.C. motor",
  ["opposes the applied voltage", "aids the applied voltage", "aids the armature current", "reduces eddy current"], 0,
  "Lenz's law: E_{b} ==opposes V==; I_{a} = (V − E_{b})/R_{a}, so it self-regulates the current.", sec=S)
P("The short-circuit test of a transformer helps us to find its",
  ["iron loss", "full load Cu loss", "Cu loss at no load", "Cu loss at any desired load"], 3,
  "As per the key, ==Cu loss at any desired load==: the SC test gives R_{eq} (and the full-load Cu loss at rated current), and Cu loss at any load = x^{2} × full-load Cu loss.", sec=S)
P("The full load copper loss and iron loss of a transformer are 6400 W and 5000 W respectively. The copper loss and iron loss at half load will be, respectively,",
  ["3200 W and 2500 W", "3200 W and 5200 W", "1600 W and 1250 W", "1600 W and 5000 W"], 3,
  "Cu loss ∝ (load)^{2} → 6400/4 = ==1600 W==; iron loss is constant = ==5000 W==.", sec=S)
P("The undesirable condition for parallel operation of dc generators is",
  ["same voltage rating", "same regulator resistance", "same percentage voltage regulation", "same percentage speed regulation"], 1,
  "Good load sharing needs the same voltage rating, similar drooping characteristics (same % regulation) and prime movers with the same speed regulation. As per the key, ==“same regulator resistance” is the condition not wanted== — it is not a requirement for parallel operation.", sec=S)
P("The condition for maximum power output (developed) of a DC motor is",
  ["E_{b} = V/2", "E_{b} = V", "R_{a} = X_{a}", "E_{b} = 0"], 0,
  "P_{m} = E_{b}I_{a} = E_{b}(V − E_{b})/R_{a} → maximum at ==E_{b} = V/2== (efficiency then < 50 %, so it is never used in practice).", sec=S)
P("Sumpner's test is conducted on transformers to determine the",
  ["temperature rise", "stray loss", "transformation ratio", "copper loss"], 0,
  "Back-to-back (Sumpner's) test loads two identical transformers at full load for a long time with little power → ==heat run / temperature rise== (and efficiency).", sec=S)
P("The all day efficiency of a transformer depends on",
  ["copper loss", "the amount of load", "the duration of load", "both (B) and (C)"], 3,
  "η_{all day} = output kWh/input kWh over 24 h → depends on ==how much load and for how long==. Distribution transformers are designed for high all-day efficiency.", sec=S)
P("The terminal voltage at half full-load in a level (flat) compound generator will be",
  ["the same as the no load voltage", "the same as the full load voltage", "more than the no-load voltage", "less than the no-load voltage"], 0,
  "As per the key, ==the same as the no-load voltage== — a level-compound generator holds its voltage practically constant over the load range.\n• Strictly, its characteristic has a small hump, so at half load V is very slightly above V_{NL}; V_{FL} = V_{NL} exactly.", sec=S)
P("A single phase, 50 Hz transformer has 100 turns on the primary and 500 turns on the secondary. If a 230 V supply is connected, the emf induced in the secondary winding at no load is",
  ["920 V", "1000 V", "1150 V", "1200 V"], 2,
  "E_{2} = 230 × 500/100 = ==1150 V==.", sec=S)
P("The main advantage of an auto transformer compared to a two-winding transformer is",
  ["higher efficiency and low kVA", "lower efficiency and high kVA", "higher efficiency and higher kVA rating", "lower efficiency and kVA"], 2,
  "Only part of the power is transformed (the rest is conducted) → less copper and loss → ==higher efficiency and higher kVA rating for the same size==. Saving of copper = K (ratio).", sec=S)
P("In a dc machine, if the thickness of the core lamination is halved, the eddy current loss will",
  ["remain the same", "become half the value", "become double the value", "become one-fourth the value"], 3,
  "P_{e} = K_{e}B_{m}^{2}f^{2}t^{2} → t halved → ==¼==. (The paper prints “cone” for core.)", sec=S)
