# TNPSC AE (Electrical) 2024 technical paper, Paper I (CEEE/2024). P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")


S = RE
P("For an H_{2}–O_{2} fuel cell, Faraday's constant F = 96500 C/g-mole, ΔG = −237191 kJ/kg-mole and ΔH = −285838 kJ/kg-mole. The maximum efficiency of the fuel cell will be",
  ["0.83", "0.9", "0.93", "0.8"], 0,
  "Maximum (ideal) efficiency η_{max} = ΔG/ΔH = 237191/285838 = ==0.83==.\n• Ideal cell emf E = −ΔG/(nF) = 237191 × 10^{3}/(2 × 96500 × 10^{3}) ≈ 1.23 V (n = 2 electrons per H_{2}).\n• Fuel cells are not limited by the Carnot efficiency.", sec=S)
P("The power of an air mass flowing in wind power generation does not depend upon",
  ["Air density", "Wind speed", "Area through which the air passes", "Moisture present in the air"], 3,
  "Wind power P = ½ρAV^{3}: it depends on air density ρ, swept area A and the cube of wind speed V — ==not on moisture== directly.\n• Doubling V gives 8 times the power; doubling the blade diameter gives 4 times.\n• Betz limit: at most 16/27 ≈ 59.3 % can be extracted.", sec=S)
P("For a wind energy generator, the ratio of the average power output of a turbine during a month or a year to the rated power output is called the",
  ["Capacity factor", "Capacity utilisation factor", "Weibull factor", "Utilisation factor"], 0,
  "==Capacity factor== = average output/rated output (= energy actually produced ÷ energy at full rating over the same period). Typical wind farms: 25–40 %.\n• Weibull distribution describes the wind-speed spread at a site.", sec=S)
P("Wind energy is harnessed by using a",
  ["Electron generator", "Turbine generator", "Vapour generator", "Steam generator"], 1,
  "The wind turns the rotor of a ==wind turbine== coupled (directly or through a gearbox) to a ==generator==.\n• HAWT (horizontal axis) is the common type; VAWT (Darrieus, Savonius) accepts wind from any direction.", sec=S)
P("Pelton turbines are suitable for high heads in the range of",
  ["60 m – 700 m", "50 m – 600 m", "40 m – 500 m", "80 m – 900 m"], 0,
  "As per the exam key, ==60 m – 700 m==. Pelton wheels are impulse turbines meant for high heads and low discharge (in many texts above about 250 m, up to well over 1000 m).\n• Francis: medium head (reaction, mixed flow); Kaplan/propeller: low head, high discharge (axial flow).", sec=S)
P("Calculate the output power from a solar cell if its efficiency is 30 %, the input power density is 1000 W/m^{2} and the area of the solar cell is 100 cm^{2}.",
  ["30 kW", "300 kW", "3000 kW", "3 W"], 3,
  "Area = 100 cm^{2} = 0.01 m^{2}. Input = 1000 × 0.01 = 10 W.\nOutput = 0.30 × 10 = ==3 W==.\n• Typical commercial silicon cells: 15–22 %; standard test condition: 1000 W/m^{2}, 25 °C, AM 1.5.", sec=S)
P("Full sunlight falls on a 15 % efficiency solar panel of area 2 m^{2} at an angle of 60° to the normal to the panel. The output power of the panel is",
  ["75 W", "500 W", "300 W", "150 W"], 3,
  "Full sunlight ≈ 1000 W/m^{2}. Power falling on the panel = 1000 × 2 × cos 60° = 1000 W.\nOutput = 0.15 × 1000 = ==150 W==.\n• Only the component normal to the surface counts: I_{incident} = I cos θ.", sec=S)
P("Calculate the number of daylight hours (sunshine hours) in Srinagar on January 1. The latitude of Srinagar is 34°05′ N.",
  ["9.77 hrs", "14.24 hrs", "8.27 hrs", "4.5 hrs"], 0,
  "Declination (Cooper): δ = 23.45° sin[360(284 + n)/365], n = 1 → δ ≈ −23.0°.\nSunrise hour angle: cos ω_{s} = −tan φ tan δ = −tan 34.08° × tan(−23.0°) ≈ 0.287 → ω_{s} ≈ 73.3°.\nDay length = 2ω_{s}/15 = ==9.77 h==.\n• Each 15° of hour angle = 1 hour; at the equinoxes (δ = 0) every place gets 12 h.", sec=S)
P("The level of solar intensity before entering the earth's atmosphere is called the",
  ["Boltzmann's constant", "Solar constant", "Fermi level constant", "Valence band constant"], 1,
  "The ==solar constant== is the radiation received per unit area normal to the sun's rays just outside the atmosphere at mean sun–earth distance: ≈ 1367 W/m^{2} (≈ 1.36 kW/m^{2}).\n• At ground level on a clear day ≈ 1000 W/m^{2}.", sec=S)
P("The earth reflects back nearly 30 % of the total solar radiant energy to space by reflection from clouds, by scattering and by reflection at the earth's surface. This is called",
  ["Irradiance", "Air mass", "Albedo", "Diffuse radiation"], 2,
  "==Albedo== is the fraction of incident solar radiation reflected back to space (earth ≈ 0.3).\n• Irradiance: power per unit area (W/m^{2}); air mass: relative path length of the sun's rays through the atmosphere (AM 1.5 standard); diffuse radiation: scattered sunlight reaching the ground.", sec=S)

S = AD
P("What is the minimum number of flip-flops required to realise a MOD 9 ripple counter?",
  ["2", "4", "6", "8"], 1,
  "n flip-flops count up to 2^{n} states; we need 2^{n} ≥ 9 → n = ==4== (2^{3} = 8 is too small). The counter is reset at the 9th state.\n• MOD-N needs ⌈log_{2} N⌉ flip-flops.", sec=S)
P("The fastest logic family is",
  ["TTL (Transistor–Transistor Logic)", "ECL (Emitter-Coupled Logic)", "IIL (Integrated-Injection Logic)", "MOS (Metal Oxide Semiconductor logic)"], 1,
  "==ECL== is the fastest (propagation delay ≈ 1 ns) because its transistors never saturate; the price is high power dissipation and a small noise margin.\n• CMOS: lowest power; I^{2}L: highest packing density; TTL: good speed–power compromise.", sec=S)
P("An n-channel (enhancement) MOSFET conducts when its gate-to-source voltage is",
  ["Positive", "Negative", "Zero", "Infinity"], 0,
  "An n-channel enhancement MOSFET needs V_{GS} ==positive== and above the threshold V_{T} to induce an n-channel.\n• p-channel needs negative V_{GS}; a depletion MOSFET conducts even at V_{GS} = 0.", sec=S)
P("A missing heart beat is detected by a",
  ["Monostable multivibrator", "Astable multivibrator", "Schmitt trigger", "Current to voltage converter"], 0,
  "A 555 ==monostable== works as a missing-pulse detector: each heartbeat pulse retriggers it; if a pulse is missing the timing period ends and the output changes, raising the alarm.\n• Astable: free-running clock; Schmitt trigger: squaring with hysteresis.", sec=S)
P("Which one of the following is not a valid rule of Boolean algebra?",
  ["A + 1 = 1", "A = A̅", "AA = A", "A + 0 = A"], 1,
  "==A = A̅== is false — a variable can never equal its own complement. The valid involution law is (A̅)̅ = A.\n• A + 1 = 1, A·A = A (idempotent), A + 0 = A (identity) are all true.", sec=S)
P("Any electrical device which offers a low resistance to current in one direction but a high resistance in the opposite direction is called a",
  ["Inductor", "Rectifier", "Resistor", "Amplifier"], 1,
  "A ==rectifier== (e.g. a p-n diode) conducts easily when forward biased and blocks when reverse biased, so it converts AC to unidirectional current.", sec=S)
P("In a monostable multivibrator (555), R = 100 kΩ and the time delay T = 100 ms. Calculate the value of C.",
  ["0.9 μF", "0.9 pF", "0.5 μF", "0.9 F"], 0,
  "For a 555 monostable T = 1.1RC → C = 0.1/(1.1 × 100 × 10^{3}) = ==0.91 μF==.\n• 555 astable: t_{H} = 0.693(R_{A} + R_{B})C, t_{L} = 0.693R_{B}C.", sec=S)
P("The output of the given circuit (12 V, 50 Hz AC source, series R, two 5.1 V zener diodes connected back to back across R_{L}) is",
  ["Square wave with a magnitude +5.8 V to −5.8 V", "Square wave with a magnitude +5.1 V to −5.1 V", "Square wave with a magnitude +5.8 V to −5.3 V", "Square wave with a magnitude +12 V to −12 V"], 0,
  "In each half cycle one zener breaks down (5.1 V) and the other is forward biased (0.7 V), so the output is clipped at 5.1 + 0.7 = ==±5.8 V== — a nearly square (flat-topped) wave because the 12 V peak is much larger.\n• Back-to-back zeners = symmetrical two-level clipper.", fig=(6, 340, 462, 625, 618), sec=S)
P("A zener diode, when used in voltage stabilisation circuits, is used in the",
  ["Reverse bias region below the breakdown voltage", "Reverse breakdown region", "Forward bias region", "Forward bias constant current mode"], 1,
  "A zener regulator works in the ==reverse breakdown region==, where the voltage stays nearly constant (V_{Z}) over a wide range of current.\n• Keep I_{Z(min)} < I_{Z} < I_{Z(max)}; series resistor R = (V_{in} − V_{Z})/(I_{Z} + I_{L}).", sec=S)

S = EM
P("A 600 V, 60 kVA, single phase alternator has an effective resistance of 0.2 Ω. A field current of 10 A produces an armature current of 210 A on short circuit and an emf of 480 V on open circuit. Calculate the synchronous impedance and reactance.",
  ["2.28 Ω, 2.27 Ω", "2.27 Ω, 2.28 Ω", "2.32 Ω, 2.34 Ω", "2.34 Ω, 2.32 Ω"], 0,
  "Z_{s} = E_{OC}/I_{SC} (same field current) = 480/210 = 2.286 Ω.\nX_{s} = √(Z_{s}^{2} − R^{2}) = √(5.224 − 0.04) = 2.277 Ω → ==2.28 Ω, 2.27 Ω==.\n• X_{s} is always slightly less than Z_{s}.", sec=S)
P("A synchronous machine with a low value of short circuit ratio has a",
  ["high stability limit", "lower stability limit", "good voltage regulation", "easier parallel operating capacity"], 1,
  "SCR ≈ 1/X_{s}(pu). Low SCR → large X_{s} → small P_{max} = EV/X_{s}, so a ==lower stability limit== and poorer regulation — but a cheaper, smaller machine.\n• High SCR (≈ 1–1.5, hydro): stable, better regulation, larger air gap, costlier.", sec=S)
P("How can the reactive power delivered by a synchronous generator be controlled?",
  ["by changing the prime mover input", "by changing the excitation", "by changing the direction of rotation", "by changing the prime mover speed"], 1,
  "On infinite bus bars, ==changing the field excitation== changes the reactive power (over-excited → supplies lagging VAr), while changing the prime mover input changes the active power.\n• P–f and Q–V are the two control loops.", sec=S)
P("At zero power factor lagging, armature reaction in an alternator is",
  ["wholly demagnetising", "wholly magnetising", "cross magnetising", "not effective"], 0,
  "At zero pf lagging the armature mmf is directly opposite the field mmf: ==wholly demagnetising==, so terminal voltage drops a lot.\n• Unity pf: cross-magnetising; zero pf leading: wholly magnetising (voltage rises).", sec=S)
P("The torque produced by a 3φ induction motor becomes maximum when the slip s is equal to",
  ["R_{2}/X_{2}", "X_{2}/R_{2}", "1", "0"], 0,
  "T_{max} occurs at s_{m} = ==R_{2}/X_{2}== (standstill rotor values).\n• T_{max} = (3/ω_{s}) E_{2}^{2}/(2X_{2}) — independent of R_{2}; adding rotor resistance only shifts s_{m}.\n• T_{st} = T_{max} when R_{2} = X_{2}.", sec=S)
P("The condition for maximum torque under running conditions is",
  ["R_{2} = X_{2}", "R_{2} = sX_{2}", "R_{2} = s", "R_{2} = s^{2}X_{2}"], 1,
  "Running torque T ∝ sR_{2}/(R_{2}^{2} + s^{2}X_{2}^{2}); dT/ds = 0 gives ==R_{2} = sX_{2}==.\n• At starting (s = 1) this becomes R_{2} = X_{2}.", sec=S)
P("A 10 kVA, 500/250 V, 50 Hz single phase transformer has a net core area of 90 cm^{2} and a maximum flux density of 1.2 T. Calculate the number of turns on the primary winding.",
  ["209", "250", "500", "221"], 0,
  "E_{1} = 4.44 f N_{1} B_{m} A → N_{1} = 500/(4.44 × 50 × 1.2 × 90 × 10^{−4}) = 500/2.398 ≈ ==209 turns==.\n• N_{2} = 209 × 250/500 ≈ 105.", sec=S)
P("A 200 V DC shunt motor delivers an output of 17 kW with an input of 20 kW. The field winding resistance is 50 Ω and the armature resistance is 0.04 Ω. Maximum efficiency will be obtained when the total armature copper losses are equal to",
  ["2632 W", "3000 W", "3680 W", "5232 W"], 0,
  "I_{L} = 20000/200 = 100 A, I_{sh} = 200/50 = 4 A, I_{a} = 96 A.\nArmature Cu loss = 96^{2} × 0.04 = 368.6 W. Total loss = 20 − 17 = 3000 W.\nConstant losses = 3000 − 368.6 = 2631.4 W. Efficiency is maximum when armature Cu loss = constant loss = ==2632 W==.", sec=S)
P("The current drawn by a 120 V DC motor with a back emf of 110 V and an armature resistance of 0.4 Ω is",
  ["4 A", "25 A", "274 A", "300 A"], 1,
  "I_{a} = (V − E_{b})/R_{a} = (120 − 110)/0.4 = ==25 A==.\n• At starting E_{b} = 0, so I = 120/0.4 = 300 A — hence a starter is needed.", sec=S)

S = MI
P("The term PLC stands for",
  ["Personal Logic Computer", "Programmable Logic Controller", "Programmable Local Computer", "Personal Logic Controller"], 1,
  "==Programmable Logic Controller== — an industrial computer that reads inputs, runs a stored (ladder-logic) program in a repeated scan cycle and drives outputs.\n• Parts: CPU, memory, input/output modules, power supply, programming device.", sec=S)
P("A D/A converter has a full scale output of 3.5 V with a resolution of approximately 14 mV. The number of bits required for conversion is",
  ["4", "8", "16", "32"], 1,
  "Number of steps ≈ 3.5 V/14 mV = 250 → 2^{n} ≥ 250 → n = ==8 bits== (2^{8} = 256; 3.5/255 ≈ 13.7 mV).\n• Resolution = V_{FS}/(2^{n} − 1).", sec=S)
P("For a 5-bit R-2R ladder network D/A converter, if logic '0' is 0 V and logic '1' is +10 V, what is the output voltage for the MSB?",
  ["2.5", "5", "1.25", "0.625"], 1,
  "In an R-2R ladder each bit contributes half the previous one: MSB → V/2 = ==5 V==, next bits 2.5, 1.25, 0.625, 0.3125 V.\n• Full-scale output = 10(1 − 1/32) = 9.6875 V.", sec=S)
P("An LCD requires a power of approximately",
  ["20 W", "20 mW", "20 μW", "20 nW"], 2,
  "LCDs do not generate light; they only control it, so they need very little power — of the order of ==microwatts== (≈ 20 μW per digit), far less than LEDs (≈ tens of mW).\n• LCDs are slow to respond and need ambient or back light.", sec=S)
P("In a CRO, two in-phase 50 Hz sinusoidal signals of the same magnitude are connected to channel 1 and channel 2 (X–Y mode). All settings for both channels are the same. The observation on the screen is",
  ["A parabola", "A straight line inclined at 45° to the X-axis", "An ellipse", "A circle of unit radius"], 1,
  "Lissajous pattern with equal amplitudes, equal frequency and 0° phase: x = y → ==a straight line at 45°==.\n• 90° phase, equal amplitude → circle; other phases → ellipse; 180° → line at 135°.\n• sin φ = y_{intercept}/y_{max}.", sec=S)
P("When measuring low resistance using a Kelvin double bridge, two sets of readings are taken, one with the current in one direction and the other with the current reversed. This is done to",
  ["correct for changes in battery voltage", "eliminate the effect of contact resistance", "eliminate the effect of resistance of leads", "eliminate the effect of thermo-electric emfs"], 3,
  "Reversing the current and averaging the two readings cancels the small ==thermo-electric emfs== at junctions of dissimilar metals, which add in one direction and subtract in the other.\n• Lead and contact resistances are removed by the double (ratio) arms and four-terminal connection.\n• Kelvin double bridge: 1 μΩ to 1 Ω.", sec=S)
P("The smallest change in a measured variable to which an instrument will respond is",
  ["Accuracy", "Resolution", "Precision", "Sensitivity"], 1,
  "==Resolution== (discrimination) is the smallest input change that gives a detectable output change.\n• Accuracy: closeness to true value; precision: repeatability; sensitivity: output change/input change; threshold: smallest input from zero.", sec=S)
P("A 53 Hz reed type frequency meter is polarised with dc. The new range of the frequency meter is",
  ["106 Hz", "26.5 Hz", "53 Hz", "79.5 Hz"], 0,
  "Unpolarised, a reed is attracted twice per cycle, so it vibrates at 2f (the reed marked 53 Hz is tuned to 106 Hz). With a dc-polarised magnet the reed is attracted once per cycle, so it resonates at f itself — the same reed now indicates ==106 Hz== (range doubled).", sec=S)
P("In the measurement of power on a balanced load by the two-wattmeter method in a 3-phase circuit, the readings of the wattmeters are 3 kW and 1 kW respectively, the latter being obtained after reversing the connections of the current coil. The power factor of the load is",
  ["0.277", "0.554", "0.625", "0.866"], 0,
  "W_{1} = 3 kW, W_{2} = −1 kW (reversed reading is negative).\ntan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}) = √3 × 4/2 = 3.464 → φ = 73.9° → pf = ==0.277==.\n• One reading negative ⇒ pf < 0.5; equal readings ⇒ pf = 1; one zero ⇒ pf = 0.5.", sec=S)
P("A moving coil instrument gives a full scale deflection with a current of 40 μA, while the internal resistance of the meter is 500 Ω. It is to be used as a voltmeter to measure a voltage range of 0–10 V. Calculate the multiplier resistance needed.",
  ["0.249 kΩ", "24.9 kΩ", "249.5 kΩ", "2.49 kΩ"], 2,
  "R_{s} = V/I_{fsd} − R_{m} = 10/(40 × 10^{−6}) − 500 = 250000 − 500 = ==249.5 kΩ==.\n• Sensitivity = 1/I_{fsd} = 25 kΩ/V. Shunt for an ammeter: R_{sh} = R_{m}/(m − 1).", sec=S)
P("The dead zone in a certain pyrometer is 0.125 percent of span. The calibration is 400 °C to 1000 °C. What temperature change might occur before it is detected?",
  ["0.75 °C", "−0.75 °C", "600 °C", "−600 °C"], 0,
  "Span = 1000 − 400 = 600 °C. Dead zone = 0.125 % × 600 = ==0.75 °C==.\n• Dead zone: the largest change of input to which the instrument does not respond (due to friction, backlash).", sec=S)

S = EC
P("100 resistors of 5 Ω each are connected in parallel. Find the effective resistance.",
  ["5 Ω", "0.5 Ω", "0.05 Ω", "0.005 Ω"], 2,
  "n equal resistors in parallel: R/n = 5/100 = ==0.05 Ω== (in series it would be 500 Ω).", sec=S)
P("The power factor of a load with active power 120 W and reactive power 100 VAR (inductive) is",
  ["0.64 lag", "0.64 lead", "0.768 lag", "0.768 lead"], 2,
  "S = √(120^{2} + 100^{2}) = 156.2 VA. pf = P/S = 120/156.2 = ==0.768 lagging== (inductive VAR ⇒ lagging).", sec=S)
P("Find the h-parameters for the two port network shown in the figure (series 20 Ω, then 40 Ω across port 2).",
  ["[25 1; −1 20]", "[20 −1; 1 25]", "[20 1; −1 25]", "[25 −1; 1 20]"], 2,
  "h_{11} = V_{1}/I_{1} (V_{2} = 0): the 40 Ω is shorted → 20 Ω.\nh_{12} = V_{1}/V_{2} (I_{1} = 0): no drop in 20 Ω → 1.\nh_{21} = I_{2}/I_{1} (V_{2} = 0): all current goes out of port 2 → −1.\nh_{22} = I_{2}/V_{2} (I_{1} = 0) = 1/40 S = 25 mS.\nSo ==[20 1; −1 25 mS]== — the paper prints h_{22} as 25, meaning 25 millisiemens.", fig=(12, 320, 138, 645, 282), sec=S)
P("Find the Z parameters of the two-port network shown (4 Ω in series with a dependent source 3I_{2} (− to + towards port 2), a 1 Ω shunt, and 1 Ω in series at port 2).",
  ["Z_{11} = 5, Z_{12} = 2, Z_{21} = 1, Z_{22} = −2", "Z_{11} = 5, Z_{12} = −2, Z_{21} = −1, Z_{22} = 2", "Z_{11} = −5, Z_{12} = −2, Z_{21} = 1, Z_{22} = 2", "Z_{11} = 5, Z_{12} = −2, Z_{21} = 1, Z_{22} = 2"], 3,
  "Middle node voltage V_{n} = 1 × (I_{1} + I_{2}).\nPort 1: V_{1} − 4I_{1} + 3I_{2} = V_{n} → V_{1} = 5I_{1} − 2I_{2}.\nPort 2: V_{2} = 1 × I_{2} + V_{n} = I_{1} + 2I_{2}.\n==Z_{11} = 5, Z_{12} = −2, Z_{21} = 1, Z_{22} = 2== (Z_{12} ≠ Z_{21}: the dependent source makes it non-reciprocal).", fig=(12, 308, 585, 672, 742), sec=S)
P("The Q factor at resonance in a parallel circuit (coil R–L in parallel with C) is",
  ["2πf_{r}L/R", "R/(2πf_{r}L)", "2π/(Rf_{r}L)", "Rf_{r}L/(2π)"], 0,
  "Q = ω_{r}L/R = ==2πf_{r}L/R== (same as the coil's Q). At resonance the circulating (tank) current is Q times the supply current; dynamic impedance R_{D} = L/(CR).\n• Series circuit: voltage magnification Q = ω_{0}L/R = (1/R)√(L/C).", sec=S)
P("A resistor R = 10 Ω and an unknown capacitor are in series. The voltage across the resistor is v_{R} = 50 sin(1000t + 45°) V. If the current leads the applied voltage by 60° (tan 60° = 1.73), find the unknown capacitance C.",
  ["58.7 μF", "57.7 μF", "50.7 μF", "55.7 μF"], 1,
  "tan φ = X_{C}/R → X_{C} = 10 × 1.732 = 17.32 Ω.\nC = 1/(ωX_{C}) = 1/(1000 × 17.32) = ==57.7 μF==.", sec=S)
P("Find the value of L at which the circuit resonates at a frequency of 1000 rad/s (branch 1: 5 Ω with L; branch 2: 10 Ω with −j12 Ω, in parallel).",
  ["18.98 H or 1.32 H", "18.98 mH or 1.32 mH", "1.898 mH or 13.2 mH", "1.898 H or 13.2 H"], 1,
  "At resonance the net susceptance is zero: X_{L}/(5^{2} + X_{L}^{2}) = 12/(10^{2} + 12^{2}) = 12/244.\n12X_{L}^{2} − 244X_{L} + 300 = 0 → X_{L} ≈ 19.0 Ω or 1.31 Ω.\nL = X_{L}/1000 → ==≈ 18.98 mH or 1.32 mH== (small rounding differences only).", fig=(13, 330, 698, 570, 838), sec=S)
P("Thevenin's resistance across the terminals X and Y of the given circuit is",
  ["20 Ω", "15 Ω", "5 Ω", "10 Ω"], 2,
  "Treat the 10 Ω between X and Y as the load and remove it; kill the sources (voltage sources → short).\nLeft side: 10 Ω. Right side: 2 + 4 + 4 = 10 Ω. These are in parallel across X–Y: R_{Th} = 10 ∥ 10 = ==5 Ω==.\n(If the middle 10 Ω were kept, the answer would be 10 ∥ 10 ∥ 10 = 3.33 Ω, which is not among the options, so the paper means the 10 Ω is the load.)", fig=(14, 272, 128, 680, 335), sec=S)
P("A 0.1 μF capacitor is charged to 200 V before being connected across a 4 kΩ resistor. Determine the initial discharge current.",
  ["5 A", "0.05 A", "0.5 A", "0.005 A"], 1,
  "At t = 0^{+} the capacitor acts like a 200 V source: i(0) = V/R = 200/4000 = ==0.05 A==, then i = 0.05 e^{−t/τ}, τ = RC = 0.4 ms.", sec=S)
P("While Thevenizing a circuit between two terminals, V_{TH} equals the",
  ["short circuit terminal voltage", "open-circuit terminal voltage", "emf of the battery nearest to the terminals", "net voltage available in the circuit"], 1,
  "V_{Th} = ==open-circuit voltage== across the terminals (load removed). R_{Th} = V_{OC}/I_{SC}, or the resistance seen with independent sources killed.\n• Norton: I_{N} = short-circuit current, R_{N} = R_{Th}.", sec=S)
P("When is maximum power transferred to the load in an electrical circuit? (R_{S} and R_{L} are the source and load resistances.)",
  ["R_{L} = R_{S}", "R_{L} = 2R_{S}", "R_{L} = R_{S}/2", "R_{L} = R_{S}^{2}"], 0,
  "Maximum power transfer theorem: ==R_{L} = R_{S}==, giving P_{max} = V^{2}/(4R_{S}) at 50 % efficiency.\n• AC: Z_{L} = Z_{S}* (complex conjugate); if only |Z_{L}| can vary, |Z_{L}| = |Z_{S}|.", sec=S)

S = DP
P("Double sideband suppressed carrier modulation is one in which the transmitted wave consists of",
  ["only lower side bands", "only upper side bands", "only the upper and lower side bands", "middle bands"], 2,
  "In DSB-SC the carrier is suppressed, so ==only the upper and lower sidebands== are sent; bandwidth = 2f_{m}, and all the power is in the sidebands (generated by a balanced/ring modulator; coherent detection needed).\n• SSB: one sideband, bandwidth f_{m}. Full AM: carrier + both sidebands, η_{max} = 33.3 %.", sec=S)
P("A symmetric (even) sequence is such that x(n) is equal to",
  ["x(−n)", "−x(−n)", "x*(−n)/2", "−x*(−n)/2"], 0,
  "Even: ==x(n) = x(−n)==; odd: x(n) = −x(−n).\n• Any signal = even part [x(n) + x(−n)]/2 + odd part [x(n) − x(−n)]/2.\n• Conjugate-symmetric: x(n) = x*(−n).", sec=S)
P("PIC is an acronym for",
  ["Programmable Interrupt Controller", "Peripheral Interface Controller", "Programmable Interval Controller", "Programmable Interrupt Communication"], 1,
  "The PIC microcontroller (Microchip) stands for ==Peripheral Interface Controller==. It uses Harvard architecture and a RISC instruction set (≈ 35 instructions in mid-range PIC16).\n• Careful: Intel 8259 is called a Programmable Interrupt Controller — a different device.", sec=S)
P("Which one of the following filters is stable?",
  ["H(z) = (5 − 4z)/(1 + z^{−1})", "H(z) = (5 + 3z)/(1 − z^{−1})", "H(z) = 5 + 3z^{−1} − 4z^{−2}", "H(z) = 1/(5 + 3z^{−1} + 4z^{−2})"], 2,
  "==H(z) = 5 + 3z^{−1} − 4z^{−2}== is an FIR filter: it has no poles except at z = 0, so it is always stable.\n(A) has a pole at z = −1 and (B) at z = 1: both on the unit circle, so not stable. Note: (D) has poles of magnitude √(4/5) ≈ 0.89, which is also inside the unit circle; the exam key takes the FIR filter (C) as the intended answer.\n• Causal LTI stable ⇔ all poles inside |z| = 1.", sec=S)
P("The Fourier transform of δ(n) is",
  ["0", "1", "u(n)", "u(n − 1)"], 1,
  "X(e^{jω}) = Σ δ(n)e^{−jωn} = ==1== for all ω — the unit impulse contains all frequencies equally.\n• Z-transform of δ(n) = 1 (ROC: entire z-plane); δ(n − k) ↔ e^{−jωk}.", sec=S)
P("Find the control word of the Intel 8255 for mode 0 operation with: Port A – output, Port B – output, Port C lower – output, Port C upper – input.",
  ["85H", "86H", "87H", "88H"], 3,
  "Control word (I/O mode): D7 = 1, D6D5 = 00 (A mode 0), D4 = 0 (A out), D3 = 1 (C upper in), D2 = 0 (B mode 0), D1 = 0 (B out), D0 = 0 (C lower out).\n1000 1000 = ==88H==.\n• Input = 1, output = 0; D7 = 0 means BSR mode.", sec=S)
P("When a program is being executed in an 8085 microprocessor, its program counter contains the",
  ["memory address of the instruction that is to be executed next", "memory address of the instruction that is currently being executed", "number of instructions in the current program that have already been executed", "total number of instructions in the program being executed"], 0,
  "The 16-bit PC always points to the ==address of the next instruction (byte) to be fetched==; it is incremented automatically after each fetch.\n• SP points to the top of the stack.", sec=S)
P("In the Intel 8085A microprocessor, the ALE signal is made high to",
  ["enable the data bus to be used as low order address bus", "latch data D_{0}–D_{7} from the data bus", "disable the data bus", "achieve all the functions listed above"], 0,
  "AD_{0}–AD_{7} is multiplexed. ALE goes high in the first T-state, telling the external latch (74LS373) that the bus now carries the ==low-order address A_{0}–A_{7}==; its falling edge latches it, after which the lines carry data.", sec=S)
P("Show the status of the CY, AC and P flags after the addition of 9CH and 64H in the following instructions:\nMVI A, 9CH\nADI 64H",
  ["CY = 1, AC = 1, P = 0", "CY = 0, AC = 0, P = 1", "CY = 1, AC = 0, P = 0", "CY = 1, AC = 1, P = 1"], 3,
  "9CH + 64H = 100H → A = 00H with a carry: CY = 1.\nLower nibbles C + 4 = 10H → carry out of bit 3: AC = 1.\nA = 00H has zero 1s (an even count): P = 1.\n==CY = 1, AC = 1, P = 1== (also Z = 1). The tick on the copy (P = 0) is wrong — even parity sets P.", sec=S)

S = PE
P("The chopper used for ON-OFF control of a dc separately excited motor has a supply voltage of 230 V dc, an on time of 10 ms and an off time of 15 ms. The chopper duty cycle will be",
  ["0.6", "0.4", "0.8", "1"], 1,
  "α = T_{on}/(T_{on} + T_{off}) = 10/25 = ==0.4==. Average output = αV_{s} = 92 V; chopping frequency = 1/25 ms = 40 Hz.", sec=S)
P("For an inverter-fed induction motor drive, calculate the drop in speed from no-load to 1100 rpm. Assume the number of poles is 4 and the frequency is 40 Hz.",
  ["1200 rpm", "200 rpm", "100 rpm", "1100 rpm"], 2,
  "N_{s} = 120f/P = 120 × 40/4 = 1200 rpm (≈ no-load speed). Drop = 1200 − 1100 = ==100 rpm== (slip = 8.3 %).\n• In V/f control the speed drop at a given torque stays almost constant at every frequency.", sec=S)
P("A boost regulator has an input voltage of 5 V and an average output voltage of 15 V. The duty cycle is",
  ["3/2", "2/3", "5/2", "15/2"], 1,
  "Boost: V_{o} = V_{s}/(1 − D) → 1 − D = 5/15 → D = ==2/3==.\n• Buck: V_{o} = DV_{s}; buck-boost: V_{o} = −DV_{s}/(1 − D).", sec=S)
P("Consider the following statements. A switched mode power supply is preferred over the continuous (linear) type because it is\n1. Suitable for use in both AC and DC\n2. More efficient\n3. Suitable for low-power circuits\n4. Suitable for high-power circuits\nOf these statements,",
  ["1 and 2 are correct", "1 and 3 are correct", "2 and 3 are correct", "2 and 4 are correct"], 2,
  "SMPS works at high switching frequency with the transistor fully on or off, so it is ==more efficient== (70–90 %) and small and light — ideal for ==low-power electronic loads== (computers, chargers). → 2 and 3.\n• Linear regulators: simple and low-noise but only 30–60 % efficient.", sec=S)
P("A step-up chopper has E_{dc} as the source voltage and α as the duty cycle. The output voltage of this chopper is given by",
  ["E_{0} = E_{dc}/(1 − α)", "E_{0} = E_{dc}/(1 + α)", "E_{0} = E_{dc}(1 − α)", "E_{0} = E_{dc}(1 + α)"], 0,
  "Step-up (boost) chopper: ==E_{0} = E_{dc}/(1 − α)== — as α → 1 the output rises sharply.\n• Step-down: E_{0} = αE_{dc}.", sec=S)
P("If pulses of different widths and heights are superimposed to produce a resultant wave with reduced harmonic content, it is called",
  ["Harmonic reduction by stepped wave inverters", "Harmonic reduction by transformer connections", "Harmonic reduction by PWM", "Harmonic reduction by multiple commutation in each half-cycle"], 0,
  "Adding several pulses (from multiple inverters or levels) of different widths and heights builds a ==stepped wave== that approximates a sine wave, cutting low-order harmonics.\n• PWM: many pulses of the same height with varying width.", sec=S)
P("Select the incorrect statement about switched mode power supplies (SMPS).",
  ["SMPS is less sensitive to changes in input voltage", "SMPS has low output ripple", "SMPS is smaller in size", "SMPS is a radio interference source"], 1,
  "Incorrect: ==\"SMPS has low output ripple\"== — high-frequency switching gives higher output ripple and noise than a linear supply, and it radiates EMI/RFI.\n• It is compact, efficient and tolerates a wide input range.", sec=S)
P("A converter which can operate in both 3-pulse and 6-pulse modes is a",
  ["1φ full converter", "3 phase half wave converter", "3 phase semi converter", "3 phase full converter"], 2,
  "The ==3-phase semi-converter== behaves as a 6-pulse converter for α < 60° (output ripple at 6f) and as a 3-pulse converter for α > 60°, when freewheeling sets in.\n• V_{o} = (3√3V_{m}/2π)(1 + cos α), V_{m} = peak phase voltage.\n• 3φ full converter: always 6-pulse; 3φ half wave: 3-pulse.", sec=S)
P("A TRIAC cannot be used in",
  ["AC voltage regulators", "Cyclo converters", "Solid state type of switch", "Inverter"], 3,
  "A TRIAC is a bidirectional, line-commutated device with low dv/dt and low frequency capability (≈ 50–400 Hz). It cannot be turned off on DC, so it is ==not used in inverters== (DC → AC needs forced commutation at higher frequencies).\nTRIACs are widely used in AC voltage regulators (fan regulators, dimmers), as static AC switches (solid-state relays) and in small cycloconverters. (The tick on the copy marks the solid-state switch, but that is a common TRIAC use.)", sec=S)
P("The thyristor circuit that directly converts AC voltage of one frequency to another frequency is called a",
  ["AC voltage controller", "Cyclo converter", "Inverter", "Chopper"], 1,
  "A ==cycloconverter== converts AC at one frequency directly to AC at another (usually lower) frequency, without a DC link — used for large, low-speed drives (cement mills, ship propulsion).\n• AC voltage controller: same frequency, variable voltage; inverter: DC → AC; chopper: DC → DC.", sec=S)
P("An inductor L is connected in series with a thyristor for",
  ["reducing switching loss", "reducing conduction loss", "dv/dt protection", "di/dt protection"], 3,
  "A series inductor limits the rate of rise of anode current: ==di/dt protection== (lets the current spread over the junction during turn-on).\n• dv/dt protection: RC snubber across the SCR.", sec=S)
P("The form factor is defined as",
  ["V_{ac}/V_{dc}", "V_{rms}/V_{av}", "V_{rms}/V_{ac}", "V_{dc}/V_{ac}"], 1,
  "Form factor = ==V_{rms}/V_{av}== (sine wave: 1.11). Ripple factor = V_{ac}/V_{dc} = √(FF^{2} − 1).\n• Crest (peak) factor = V_{peak}/V_{rms} (sine: 1.414).", sec=S)

S = PS
P("Choose the wrong one. Current transients can lead to serious damage mainly to",
  ["Circuit breakers", "Circuit switches", "Current transformers", "Potential transformers"], 3,
  "Heavy transient (fault/switching) currents stress the devices that carry the line current — breakers, switches and CTs (thermal and mechanical forces). ==Potential transformers== are connected across the line and carry only tiny currents, so they are the odd one out.", sec=S)
P("Which type of distance protection relay is used for long transmission lines?",
  ["Reactance type relay", "Mho type relay", "Impedance relay", "Resistance type relay"], 1,
  "The ==mho (admittance) relay== is inherently directional and least affected by power swings, which are severe on long lines.\n• Reactance relay: short lines (unaffected by arc resistance); impedance relay: medium lines.", sec=S)
P("Consider the following statements:\n(1) It is easier to construct the Y-bus matrix as compared to the Z-bus.\n(2) The Z-bus is a full matrix while the Y-bus is sparse.\n(3) The Y-bus can be easily modified whenever the network changes, as compared to the Z-bus.\nChoose the correct statement.",
  ["(1) and (2)", "(2) and (3)", "(1) and (3)", "(1), (2) and (3)"], 3,
  "Y-bus is built directly by inspection (Y_{ii} = sum of admittances at bus i, Y_{ij} = −y_{ij}), is sparse (most buses are not connected to each other) and a line change only alters a few elements. Z-bus is full. ==All three are correct==.\n• Z-bus is preferred for fault studies; Y-bus for load flow.", sec=S)
P("The critical clearing time of a fault in a power system is related to the",
  ["Reactive power limit", "Short circuit current limit", "Steady state stability limit", "Transient stability limit"], 3,
  "The critical clearing angle/time is the latest moment at which a fault can be cleared without losing synchronism — a ==transient stability== limit, found by the equal area criterion.\n• δ_{cr}: cos δ_{cr} = [(π − 2δ_{0}) sin δ_{0} − cos δ_{0}] for a fault that drops P_{e} to zero.", sec=S)
P("Using the nominal π method, find the sending end voltage of a 250 km, 3 phase, 50 Hz transmission line delivering 25 MVA at 0.8 lagging power factor to a balanced load at 132 kV. The line conductors are spaced equally 3 m apart; the conductor resistance is 0.11 Ω/km and its effective diameter is 1.6 cm. Neglect leakage.",
  ["143 kV", "147 kV", "150 kV", "152 kV"], 0,
  "R = 27.5 Ω; L = 2 × 10^{−7} ln(300/(0.7788 × 0.8)) × 250 km ≈ 0.309 H → X ≈ 97 Ω; C = 2πε_{0}/ln(300/0.8) × 250 km ≈ 2.35 μF → Y ≈ 7.37 × 10^{−4} S.\nV_{R} = 76.2 kV/phase, I_{R} = 109.3 A at −36.9° = 87.5 − j65.6 A. Half-capacitance current j28.1 A → line current 87.5 − j37.5 A.\nV_{S} = V_{R} + IZ ≈ 82.3 + j7.5 kV → 82.6 kV/phase → ==≈ 143 kV== line.", sec=S)
P("For a given receiving end voltage in a long transmission line, the sending end voltage is more than the actual value when calculated by the",
  ["Nominal π method", "Nominal T method", "Load end capacitance method", "Nominal π and T method"], 0,
  "Compared with the exact (distributed) solution V_{S} = V_{R}(1 + YZ/2) + ZI(1 + YZ/6), the ==nominal π== method uses ZI with no capacitive correction, so it gives a slightly higher sending end voltage; nominal T uses ZI(1 + YZ/4), a slightly lower one.", sec=S)
P("The percentage voltage regulation of a short transmission line at lagging power factor is given by (I = current per phase, V_{R} = receiving end phase voltage, R and X_{L} = resistance and inductive reactance per phase, φ_{R} = power factor angle)",
  ["(IR cos φ_{R} + IX_{L} sin φ_{R})/V_{R}", "(IR cos φ_{R} − IX_{L} sin φ_{R})/V_{R}", "(IR sin φ_{R} + IX_{L} cos φ_{R})/V_{R}", "(IR sin φ_{R} − IX_{L} cos φ_{R})/V_{R}"], 0,
  "Approximate regulation (× 100 %) = ==(IR cos φ_{R} + IX_{L} sin φ_{R})/V_{R}== for lagging pf; for leading pf the second term becomes negative and regulation can be zero or negative.\n• Zero regulation when tan φ = R/X (leading).", sec=S)
P("The rated voltage of a 3 phase power system is given as the",
  ["RMS line to line voltage", "RMS phase voltage", "Peak phase voltage", "Peak line to line voltage"], 0,
  "System voltages (11 kV, 33 kV, 110 kV, 230 kV, 400 kV) are always quoted as ==rms line-to-line== values. Phase voltage = V_{L}/√3.", sec=S)
P("The typical values of a modern thermal power plant having 34 % overall efficiency are η_{boiler} = 0.92 (printed 0.42), η_{cycle} = 0.44, η_{turbine (mech)} = 0.95 and η_{generator} = 0.93. The power consumed by the auxiliaries of the plant is",
  ["3 %", "4 %", "5 %", "6 %"], 2,
  "Gross efficiency = 0.92 × 0.44 × 0.95 × 0.93 = 0.358. Overall (net) = 0.34 = 0.358 × (1 − aux) → aux = 1 − 0.34/0.358 ≈ ==5 %==.\nNote: the paper prints η_{boiler} = 0.42, which is a misprint for 0.92 (with 0.42 the product would be only 16 %, below the stated 34 %).", sec=S)

S = CS
P("PID controllers are tuned based on the frequency response of the closed loop system by",
  ["using the open loop gain corresponding to marginal stability", "using the maximum amplitude of response", "using the maximum value of phase", "using the minimum value of phase"], 0,
  "Ziegler–Nichols (ultimate gain) method: raise K_{p} until sustained oscillation — the ==gain at marginal stability K_{u}== and period P_{u}. Then K_{p} = 0.6K_{u}, T_{i} = 0.5P_{u}, T_{d} = 0.125P_{u}.", sec=S)
P("The static error constant K_{v} is finite and non-zero for a ______ system.",
  ["type 0", "type 1", "type 2", "type 3"], 1,
  "K_{v} = lim s→0 sG(s): zero for type 0, ==finite for type 1== (e_{ss} = 1/K_{v} for ramp), infinite for type 2 and higher.\n• K_{p}: finite for type 0; K_{a}: finite for type 2.", sec=S)
P("If the open-loop transfer function has one pole in the right half of the s-plane, the closed loop system will be stable if the Nyquist plot of GH",
  ["does not encircle the (−1 + j0) point", "encircles the (−1 + j0) point once in the counter-clockwise direction", "encircles the (−1 + j0) point once in the clockwise direction", "encircles the origin once in the counter-clockwise direction"], 1,
  "Nyquist: N = P − Z (counter-clockwise encirclements of −1). For stability Z = 0, so N = P = 1: ==one counter-clockwise encirclement of −1 + j0==.", sec=S)
P("A system is stable if",
  ["all the poles of the characteristic equation are in the left half of the s-plane", "one pole is in the left half and the remaining poles are in the right half", "one of the poles is in the right half of the s-plane", "one of the poles lies on the origin"], 0,
  "BIBO stable ⇔ ==all closed-loop poles lie in the left half of the s-plane==. Simple poles on the jω axis (or at the origin) → marginally stable; any RHP pole → unstable.", sec=S)
P("Consider the unity feedback system whose open loop transfer function is G(s) = k/[s(s + 1)(s + 4)]. Design a lag-lead compensator G_{c}(s) such that the static velocity error constant is 10 s^{−1}, the phase margin is 50° and the gain margin is 10 dB or more.",
  ["G_{c}(s) = (2.5s + 1)(50s + 1)/[(50s + 1)(0.25s + 1)]", "G_{c}(s) = (2.5s + 1)(5s + 1)/[(0.25s + 1)(50s + 1)]", "G_{c}(s) = (0.25s + 1)(50s + 1)/[(2.5s + 1)(5s + 1)]", "G_{c}(s) = (50s + 1)(0.25s + 1)/[(25s + 1)(5s + 1)]"], 1,
  "Ogata's design: lead part (2.5s + 1)/(0.25s + 1) (zero at 0.4, pole at 4: β = 10) and lag part (5s + 1)/(50s + 1) (zero at 0.2, pole at 0.02) → ==G_{c} = (2.5s + 1)(5s + 1)/[(0.25s + 1)(50s + 1)]==, with K = 40 for K_{v} = K/4 = 10.\n• In a lag-lead compensator the lead zero/pole are at higher frequencies, the lag pair near the origin.", sec=S)
P("The steady state error of a type 1 system (for a unit step input) is",
  ["1", "2", "0", "4"], 2,
  "Type 1 has K_{p} = ∞, so e_{ss} = 1/(1 + K_{p}) = ==0== for a step. For a ramp e_{ss} = 1/K_{v} (finite); for a parabola e_{ss} = ∞.", sec=S)
P("A second order control system is described by the differential equation 4 d^{2}c/dt^{2} + 8 dc/dt + 16c(t) = 16u(t). The damping ratio and natural frequency of this system are respectively",
  ["0.25 and 2 rad/s", "0.5 and 2 rad/s", "0.25 and 4 rad/s", "0.50 and 4 rad/s"], 1,
  "Divide by 4: c″ + 2c′ + 4c = 4u → s^{2} + 2s + 4. ω_{n}^{2} = 4 → ω_{n} = 2 rad/s; 2ζω_{n} = 2 → ζ = ==0.5, ω_{n} = 2 rad/s==.\n• Peak overshoot at ζ = 0.5 ≈ 16.3 %.", sec=S)
P("The transfer function of the circuit shown (series C, output across shunt R) is",
  ["1/(1 + sRC)", "sRC/(1 + sRC)", "sRC/(1 − sRC)", "1 + sRC"], 1,
  "V_{o}/V_{i} = R/(R + 1/sC) = ==sRC/(1 + sRC)== — a high-pass (differentiating / lead-type) network.\n• Swapping R and C gives the low-pass 1/(1 + sRC).", fig=(24, 375, 312, 615, 428), sec=S)
P("In a control system, the use of negative feedback",
  ["eliminates the chances of instability", "increases the reliability", "reduces the effects of disturbance and noise signals in the forward path", "increases the influence of variations of component parameters on system performance"], 2,
  "Negative feedback ==reduces the effect of disturbances and noise== entering the forward path, reduces sensitivity to parameter changes and increases bandwidth — at the cost of reduced gain and a possible tendency towards instability (it does not eliminate it).", sec=S)
P("The open loop transfer function of a system is G(s) = k/[s(s + A)], where k and A are constants. How many poles and zeros are there in the transfer function?",
  ["One, zero", "Two, zero", "Three, one", "Zero, two"], 1,
  "Poles at s = 0 and s = −A: ==two poles==; the numerator is a constant, so ==no finite zeros== (two zeros at infinity).\n• It is a type 1, second order system.", sec=S)

S = MI
P("In a ramp type DVM, the sample rate multivibrator determines the rate at which",
  ["it oscillates", "the clock pulses are generated", "its amplitude varies", "the measurement cycles are initiated"], 3,
  "The sample-rate multivibrator starts each new ramp, i.e. sets how often ==measurement cycles are initiated== (and resets the counter). The clock oscillator separately provides the counting pulses.\n• Ramp DVM: simple but sensitive to noise; dual-slope rejects noise.", sec=S)

S = EMF
P("The open circuit and short circuit impedances of a line are 100 Ω each. The characteristic impedance of the line is",
  ["100√2 Ω", "100 Ω", "100/√2 Ω", "50 Ω"], 1,
  "Z_{0} = √(Z_{OC} Z_{SC}) = √(100 × 100) = ==100 Ω==.\n• Also Z_{0} = √(L/C) for a lossless line.", sec=S)
P("According to Faraday's law, the abbreviation EMF stands for",
  ["Electromagnetic Force", "Electromagnetic Field", "Electromagnetic Friction", "Electromotive Force"], 3,
  "EMF = ==electromotive force== — the induced voltage e = −N dφ/dt (Lenz's law gives the minus sign). It is measured in volts and is not actually a force.", sec=S)
P("Which one of the following gives the correct relationship between the coefficient of coupling (k), self inductances (L_{1} and L_{2}) and mutual inductance (M) of inductively coupled coils?",
  ["k = M/√(L_{1}L_{2})", "k = M√(L_{1}L_{2})", "k = M/(L_{1}L_{2})", "k = M L_{1}L_{2}"], 0,
  "==k = M/√(L_{1}L_{2})==, 0 ≤ k ≤ 1 (k = 1: perfect coupling, all flux links both coils).\n• Series aiding L = L_{1} + L_{2} + 2M; opposing L = L_{1} + L_{2} − 2M.", sec=S)
P("Which of the following equations is not a Maxwell's equation for a static electromagnetic field in a linear homogeneous medium?",
  ["∇ · B = 0", "∇ × D = 0", "∮ D · ds = Q", "∇^{2}A = μ_{0}J"], 3,
  "∇·B = 0, ∇ × E = 0 (so ∇ × D = 0 in a homogeneous medium) and Gauss's law ∮D·ds = Q are Maxwell's static equations. ==∇^{2}A = −μ_{0}J== is the vector Poisson equation derived from them (and printed here even without the minus sign) — not one of Maxwell's equations.", sec=S)
P("A parallel plate capacitor has an area of 0.8 m^{2} and a separation of 0.1 mm, with a dielectric for which ε_{r} = 1000 and a field of 10^{6} V/m. Determine the capacitance.",
  ["60.59 μF", "65.13 μF", "68.02 μF", "70.83 μF"], 3,
  "C = ε_{0}ε_{r}A/d = 8.854 × 10^{−12} × 1000 × 0.8/(0.1 × 10^{−3}) = ==70.83 μF==. (The field 10^{6} V/m gives V = Ed = 100 V, not needed for C.)", sec=S)
P("A charge Q is uniformly distributed throughout a sphere of radius a. Taking the potential at infinity as zero, the potential at r = b < a is",
  ["−∫_{∞}^{b} Qr/(4πε_{0}a^{3}) dr", "−∫_{∞}^{b} Q/(4πε_{0}r^{2}) dr", "−∫_{∞}^{a} Q/(4πε_{0}r^{2}) dr − ∫_{a}^{b} Qr/(4πε_{0}a^{3}) dr", "−∫_{∞}^{a} Q/(4πε_{0}r^{3}) dr"], 2,
  "V = −∫E·dl, and E changes form at r = a: outside E = Q/(4πε_{0}r^{2}); inside E = Qr/(4πε_{0}a^{3}). So integrate in two parts: ==−∫_{∞}^{a} Q/(4πε_{0}r^{2}) dr − ∫_{a}^{b} Qr/(4πε_{0}a^{3}) dr==.\nResult: V = (Q/8πε_{0}a)(3 − b^{2}/a^{2}).", sec=S)

S = EC
P("A high-Q circuit is a resonant circuit in which the quality factor is",
  ["> 5", "≥ 5", "≤ 5", "< 5"], 1,
  "By the usual rule of thumb (as in the key), a circuit with ==Q ≥ 5== is called high-Q (some texts use Q ≥ 10). High Q → sharp resonance, narrow bandwidth BW = f_{r}/Q.", sec=S)

S = EMF
P("______ is Poisson's equation (V = electric potential, ρ = charge density, ε_{0} = permittivity).",
  ["∇^{2}V = −ρ/ε_{0}", "∇V = −ρ/ε_{0}", "∇^{2}V = ρ/ε_{0}", "∇V = ρ/ε_{0}"], 0,
  "From ∇·E = ρ/ε and E = −∇V: ==∇^{2}V = −ρ/ε==. In a charge-free region it reduces to Laplace's equation ∇^{2}V = 0.", sec=S)
P("The finite sheet 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 (printed 0 ≤ xy ≤ 1) on the z = 0 plane has a charge density ρ_{s} = xy(x^{2} + y^{2} + 25)^{3/2} nC/m^{2}. Find the total charge on the sheet.",
  ["33.15 nC", "30 nC", "13.15 nC", "131 nC"], 0,
  "Q = ∫_{0}^{1}∫_{0}^{1} xy(x^{2} + y^{2} + 25)^{3/2} dx dy. Integrating in x: ∫x(x^{2} + y^{2} + 25)^{3/2}dx = (1/5)(x^{2} + y^{2} + 25)^{5/2}; then integrate in y.\nQ = (1/35)[27^{7/2} − 2 × 26^{7/2} + 25^{7/2}] ≈ ==33.15 nC== (Sadiku's problem; the limit is the square 0 ≤ y ≤ 1).", sec=S)
P("Point charges 30 nC, −20 nC and 10 nC are located at (−1, 0, 2), (0, 0, 0) and (1, 5, −1) respectively. The total flux leaving a cube of side 6 m centred at the origin is",
  ["−20 nC", "10 nC", "20 nC", "30 nC"], 1,
  "The cube spans −3 to 3 on each axis. (1, 5, −1) has y = 5, outside. Enclosed charge = 30 − 20 = ==10 nC== = flux leaving (Gauss's law, ψ = Q_{enc}).", sec=S)
P("The plane z = 10 m carries a charge of 20 nC/m^{2}. The electric field intensity at the origin is",
  ["−10 a_{z} V/m", "−18π a_{z} V/m", "−72π a_{z} V/m", "−360π a_{z} V/m"], 3,
  "Infinite sheet: |E| = ρ_{s}/(2ε_{0}) = 20 × 10^{−9}/(2 × 10^{−9}/36π) = 360π V/m. The origin is below the sheet, so E points in −a_{z}: ==−360π a_{z} V/m== (≈ −1131 a_{z}).", sec=S)
P("If total charge Q occupies a volume V, then the volume charge density ρ is",
  ["Q/(2V)", "Q/V^{2}", "Q·V", "Q/V"], 3,
  "ρ_{v} = ==Q/V== (C/m^{3}); for non-uniform charge ρ_{v} = dQ/dV and Q = ∫ρ_{v} dV.\n• Surface: ρ_{s} = Q/A (C/m^{2}); line: ρ_{L} = Q/l (C/m).", sec=S)

S = RE
P("Chemical energy is converted to ______ energy by a fuel cell.",
  ["Solar", "Potential", "Electrical", "Mechanical"], 2,
  "A fuel cell converts the chemical energy of a fuel (H_{2}) and an oxidant (O_{2}) directly into ==electrical energy== (DC), with water and heat as by-products — no combustion, no Carnot limit.", sec=S)
P("The type of battery commonly used in modern electric vehicles due to its high energy density and efficiency is",
  ["Nickel–Cadmium", "Lead–Acid", "Lithium–Ion", "Alkaline"], 2,
  "==Lithium-ion== cells: ≈ 150–250 Wh/kg, ≈ 3.6–3.7 V per cell, high efficiency, long cycle life, no memory effect.\n• Lead-acid: ≈ 30–40 Wh/kg, 2 V/cell; Ni-Cd: 1.2 V/cell with memory effect.", sec=S)
P("The ion exchange membrane in a fuel cell is permeable to",
  ["all gases", "oxygen ions", "hydrogen ions", "both oxygen and hydrogen ions"], 2,
  "In a PEM (proton exchange membrane) fuel cell the polymer membrane (Nafion) lets only ==hydrogen ions (protons)== pass from anode to cathode; electrons flow through the external circuit.\n• Anode: H_{2} → 2H^{+} + 2e^{−}; cathode: ½O_{2} + 2H^{+} + 2e^{−} → H_{2}O.", sec=S)
P("Ethanol is a",
  ["inflammable coloured bio fuel", "flammable colourless bio fuel", "flammable coloured bio fuel", "inflammable colourless bio fuel"], 1,
  "Ethanol (C_{2}H_{5}OH) is a ==flammable, colourless== liquid bio-fuel made by fermenting sugars (sugarcane, molasses, maize). Blended with petrol (E10, E20).\n• Note: 'inflammable' also means 'easily burnt'; the key uses 'flammable'.", sec=S)
P("The operating temperature of Molten Carbonate Fuel Cells (MCFCs) is around",
  ["650 °C", "750 °C", "850 °C", "950 °C"], 0,
  "MCFC: about ==650 °C== (molten Li/K carbonate electrolyte; can use natural gas directly).\n• PEMFC ≈ 80 °C, PAFC ≈ 200 °C, AFC ≈ 70–100 °C, SOFC ≈ 800–1000 °C.", sec=S)
P("A community requires 60 kW of power output to meet its daily electricity needs, and 100 m of gross head is available. What design discharge is required to meet the community's electricity needs? Assume an overall efficiency of 55 %.",
  ["0.011 m^{3}/s", "0.111 m^{3}/s", "0.001 m^{3}/s", "0.010 m^{3}/s"], 1,
  "P = ηρgQH → Q = 60000/(0.55 × 1000 × 9.81 × 100) = ==0.111 m^{3}/s==.\n• Hydro power P (kW) ≈ 9.81 QHη.", sec=S)
P("The power extracted by the turbine of a wind energy conversion system is directly proportional to (V = velocity of the wind)",
  ["V^{2}", "V^{3}", "V^{1/2}", "V^{1/3}"], 1,
  "P = ½C_{p}ρAV^{3} ∝ ==V^{3}== — a 10 % rise in wind speed gives about 33 % more power, so tall towers (faster winds) pay off.", sec=S)
P("Five measured wind speeds are 2, 4, 7, 8 and 9 m/s. Find the standard deviation.",
  ["6 m/s", "2.92 m/s", "7 m/s", "8.56 m/s"], 1,
  "Mean = 30/5 = 6 m/s. Squared deviations: 16, 4, 1, 4, 9 → sum 34.\nSample standard deviation σ = √(34/(5 − 1)) = √8.5 = ==2.92 m/s== (dividing by n would give 2.61 m/s).", sec=S)
P("At Nagpur the following observations were made: theoretical maximum possible sunshine hours = 9.5 h, average measured length of a day (sunshine) during April = 9.0 h, solar radiation for a clear day H_{0} = 2100 kJ/m^{2}/day, constants a = 0.27, b = 0.50. The average daily global radiation will be",
  ["1554 kJ/m^{2}/day", "1695 kJ/m^{2}/day", "1955 kJ/m^{2}/day", "1454 kJ/m^{2}/day"], 0,
  "Angstrom–Prescott relation: H = H_{0}(a + b n/N) = 2100 (0.27 + 0.50 × 9.0/9.5) = 2100 × 0.744 ≈ 1562 kJ/m^{2}/day — the nearest option is ==1554 kJ/m^{2}/day== (the small gap is due to rounding in the source).", sec=S)
P("The material most commonly used for solar cells is",
  ["Rubidium", "Silicon", "Nickel", "Chromium"], 1,
  "==Silicon== (mono-crystalline, poly-crystalline, amorphous) — band gap 1.1 eV, abundant and well-understood. Others: CdTe, CIGS, GaAs (space), perovskites.", sec=S)

S = AD
P("The drawback of the SR flip-flop is",
  ["no change in next state", "change in next state", "present and next states are same", "indeterminate next state"], 3,
  "With S = R = 1 the SR flip-flop gives an ==indeterminate (invalid) next state==. The JK flip-flop removes this by toggling when J = K = 1; the D flip-flop avoids it by never allowing S = R.", sec=S)
P("Choose the right one. Using De Morgan's laws, find the complement of (A′ + B)C′ (the paper prints (A′ + B′)C′).",
  ["AB′ + C", "A + BC′", "A′ + BC", "AB + C′"], 0,
  "[(A′ + B)C′]′ = (A′ + B)′ + (C′)′ = A·B′ + C = ==AB′ + C==.\nNote: as printed, (A′ + B′)C′, the complement would be AB + C, which is not among the options — so the B′ inside the bracket is a misprint for B, matching the key.\n• De Morgan: (X + Y)′ = X′Y′, (XY)′ = X′ + Y′.", sec=S)
P("Simplify Z = (A̅ + B)(A + B).",
  ["AB", "A̅B̅", "A", "B"], 3,
  "(A̅ + B)(A + B) = A̅A + A̅B + AB + B = 0 + B(A̅ + A + 1) = ==B==. (Distributive form: (X + B)(Y + B) = XY + B with XY = A̅A = 0.)", sec=S)
P("The output X of the circuit shown in the figure (an XOR gate of A and B, and a NOR gate of A and B̅ (bubble on the B input), both feeding an AND gate) will be",
  ["AB", "A̅B", "AB̅", "A̅B̅"], 1,
  "XOR = A̅B + AB̅. NOR with inverted B input = (A + B̅)′ = A̅B.\nX = (A̅B + AB̅)·A̅B = ==A̅B==.", fig=(30, 320, 740, 640, 860), sec=S)
P("The unit of measurement of slew rate in an operational amplifier is (V = volts, S = seconds)",
  ["V/s", "V/ms", "V/μs", "V/ns"], 2,
  "Slew rate = maximum rate of change of output voltage, quoted in ==V/μs== (741: 0.5 V/μs).\n• Full-power bandwidth f_{max} = SR/(2πV_{m}).", sec=S)
P("In a common emitter amplifier the current gain β = 100 and the collector current is 2 mA. The approximate base current will be",
  ["2 μA", "50 μA", "20 μA", "5 μA"], 2,
  "I_{B} = I_{C}/β = 2 mA/100 = ==20 μA==; I_{E} = I_{C} + I_{B} = 2.02 mA; α = β/(1 + β) ≈ 0.99.", sec=S)
P("The frequency at which the amplifier gain is 0 dB is called the ______ frequency.",
  ["unity gain", "midrange", "break", "corner"], 0,
  "0 dB = gain of 1 → the ==unity-gain frequency== (unity-gain bandwidth; for op-amps equal to the gain-bandwidth product, 1 MHz for the 741).\n• Break/corner frequency: where gain is 3 dB down.", sec=S)
P("An RC coupled amplifier has",
  ["excellent impedance matching", "excellent frequency response", "less number of components", "maximum power output"], 1,
  "RC coupling gives a ==flat, wide frequency response== over the audio range and is cheap and compact — used in voltage amplifier stages.\n• Drawbacks: poor impedance matching and low efficiency; transformer coupling is used for power stages.", sec=S)
P("In which of the following oscillators can the frequency not be varied?",
  ["Phase shift oscillator", "Crystal oscillator", "Hartley oscillator", "Colpitts oscillator"], 1,
  "A ==crystal oscillator== runs at the crystal's fixed resonant frequency (very high Q ≈ 10^{4}–10^{6}), giving excellent stability but essentially no tuning.\n• Series resonance f_{s} < parallel resonance f_{p} (very close).", sec=S)
P("After V_{DS} reaches the pinch-off value V_{P} in a JFET, the drain current I_{D} becomes",
  ["zero", "low", "saturated", "reversed"], 2,
  "Beyond pinch-off the channel current stays almost constant: I_{D} is ==saturated== at I_{D} = I_{DSS}(1 − V_{GS}/V_{P})^{2}. This is the active (amplifier) region.", sec=S)
P("The ______ configuration of a BJT is used as a buffer.",
  ["Common Emitter", "Common Collector", "Common Base", "Common Emitter and Common Base"], 1,
  "The ==common collector (emitter follower)== has voltage gain ≈ 1, very high input impedance and low output impedance — ideal for buffering/impedance matching.\n• CE: highest power gain, 180° phase shift; CB: low input impedance, high-frequency use.", sec=S)

S = EM
P("A synchronous motor is operating on no-load at unity power factor. If the field current is increased, the power factor will become",
  ["leading and the current will decrease", "lagging and the current will increase", "lagging and the current will decrease", "leading and the current will increase"], 3,
  "Over-excitation makes the motor draw a ==leading current, and the current increases== (it rises on both sides of the minimum at unity pf — the V-curve).\n• Under-excited: lagging pf. An over-excited motor at no load = synchronous condenser.", sec=S)
P("A motor that uses an electronic commutator is known as a",
  ["Stepper Motor", "Brushless DC Motor", "Permanent Magnet Synchronous Motor", "Induction Motor"], 1,
  "The ==BLDC motor== replaces brushes and commutator with an electronic inverter switched by rotor position sensors (Hall sensors) — low maintenance, high efficiency.", sec=S)
P("The pitch factor for a 5/6 short pitch winding is",
  ["0.966", "0.833", "1.0", "3.454"], 0,
  "Short by 1/6 of a pole pitch: α = 180°/6 = 30°. K_{p} = cos(α/2) = cos 15° = ==0.966==.\n• 5/6 pitch eliminates the 5th and 7th harmonics substantially; for the n-th harmonic K_{pn} = cos(nα/2).", sec=S)
P("For an induction motor operating at slip s, the ratio of gross (mechanical) power output to air gap power is equal to",
  ["(s − 1)", "(1 − s)", "(1 − s)^{2}", "√(1 − s)"], 1,
  "P_{ag} : P_{cu2} : P_{mech} = 1 : s : (1 − s). So P_{mech}/P_{ag} = ==1 − s==.\n• Rotor efficiency ≈ 1 − s.", sec=S)
P("The use of a higher flux density in transformer design",
  ["reduces the weight per kVA", "increases the weight per kVA", "has no relation with the weight of the transformer", "increases the weight per kW"], 0,
  "Higher B_{m} means less core area for the same voltage (E = 4.44fNB_{m}A), so ==less weight per kVA== — limited by higher core loss and magnetising current (CRGO ≈ 1.5–1.7 T).", sec=S)
P("What is the frequency of the rotor current of a 50 Hz induction motor operating at 2 % slip?",
  ["1 Hz", "100 Hz", "2 Hz", "50 Hz"], 0,
  "f_{r} = s f = 0.02 × 50 = ==1 Hz==. (At standstill s = 1 → f_{r} = 50 Hz.)", sec=S)
P("Lamination reduces the",
  ["magnetic reluctance and core losses at low flux densities", "magnetic reluctance and core losses at high flux densities", "magnetic reluctance and copper losses at low flux densities", "magnetic reluctance and copper losses at high flux densities"], 1,
  "As per the key, laminated cores keep ==core (eddy current) losses and reluctance low at the high flux densities== used in machines; thin insulated sheets (0.35–0.5 mm) break up eddy current paths (P_{e} ∝ B_{m}^{2}f^{2}t^{2}).\n• Hysteresis loss is reduced by silicon steel, not by laminating.", sec=S)
P("Choose the right matches. The effect of armature reaction in alternators:\n1. Under unity pf load – cross magnetises\n2. Under unity pf load – demagnetises\n3. Under zero pf lagging load – demagnetises\n4. Under zero pf lagging load – cross demagnetises",
  ["1 and 3 are correct", "1 and 2 are correct", "2 and 3 are correct", "3 and 4 are correct"], 0,
  "Unity pf → ==cross-magnetising== (distorts the field); zero pf lagging → ==wholly demagnetising==; zero pf leading → wholly magnetising. So ==1 and 3==.", sec=S)
P("A 4 pole DC generator runs at 750 rpm and generates an emf of 240 V. The armature is wave-wound and has 792 conductors. If the total flux from each pole is 0.0145 Wb, what is the leakage coefficient?",
  ["4.6", "1.2", "2", "3"], 1,
  "E = φZNP/(60A), wave A = 2: φ (useful) = 240 × 60 × 2/(792 × 750 × 4) = 0.01212 Wb.\nLeakage coefficient = total flux/useful flux = 0.0145/0.01212 ≈ ==1.2==.", sec=S)
P("The most economical method of finding the no load losses of a large dc shunt motor is the ______ test.",
  ["Swinburne's", "Hopkinson's", "Retardation", "Field"], 0,
  "==Swinburne's (no-load) test== runs the machine as a motor at no load and needs very little power, so it is cheapest. Drawback: losses on load (temperature, armature reaction) are not captured.\n• Hopkinson's: two identical machines back to back (full-load test with small input); field test: series machines; retardation: rotational losses.", sec=S)
P("Due to armature reaction, the armature magnetic field has the following effects:\n(i) It demagnetises the main flux\n(ii) It magnetises the main flux\n(iii) It cross-magnetises the main flux\n(iv) It does not have any effect on the main flux",
  ["(i) and (ii)", "(i), (ii), (iii) and (iv)", "(i) and (iii)", "(ii) and (iv)"], 2,
  "In a DC machine (brushes on GNA) armature reaction ==demagnetises== (weakens the net flux, due to saturation) and ==cross-magnetises== (distorts the field, shifting the MNA) → (i) and (iii).\n• Remedies: compensating windings, interpoles, brush shift.", sec=S)

S = MI
P("Capacitive transducers",
  ["are used for dynamic measurements", "act as high pass filters", "both (A) and (B)", "are used for both static and dynamic measurements and act as notch filter"], 2,
  "A capacitive transducer with its series charging resistance behaves like an RC ==high-pass filter==, so it responds poorly to static (dc) inputs and is mainly used for ==dynamic measurements== → both.\n• C = εA/d: change d, A or ε; very sensitive, high output impedance, needs guard rings against fringing.", sec=S)
P("A tape receives 12,000 numbers per second. The tape speed is 1.5 m/s. Determine the number density on the tape.",
  ["8 numbers/mm", "3 numbers/mm", "5 numbers/mm", "10 numbers/mm"], 0,
  "Density = rate/speed = 12000/(1.5 × 1000 mm) = ==8 numbers per mm==.", sec=S)
P("A piezometer is used for measuring",
  ["gauge pressure", "vacuum", "absolute pressure", "pressure difference between two fields"], 0,
  "A piezometer tube measures moderate ==gauge pressure== of a liquid (height of liquid column). It cannot measure negative (vacuum) pressure or gas pressure.\n• U-tube manometer: gauge/vacuum; differential manometer: pressure difference.", sec=S)
P("Match the following:\n(a) Hay's bridge – 1. Capacitance\n(b) Anderson bridge – 2. Low resistance\n(c) Wien bridge – 3. Inductance of high Q coils\n(d) Kelvin double bridge – 4. Frequency",
  ["a-4, b-1, c-3, d-2", "a-2, b-3, c-4, d-1", "a-3, b-1, c-4, d-2", "a-3, b-1, c-2, d-4"], 2,
  "Hay → high-Q inductance (3); Anderson → as given, capacitance (1) (it can measure capacitance as well as inductance); Wien → frequency (4); Kelvin double → low resistance (2). ==a-3, b-1, c-4, d-2==.", sec=S)
P("Turns compensation is used in a current transformer primarily for the reduction of",
  ["phase angle error", "both ratio and phase angle error", "ratio error; reduction in phase angle error is incidental", "none of the above"], 2,
  "Removing one or two secondary turns raises the actual ratio towards the nominal value, so turns compensation mainly corrects the ==ratio error==; its effect on phase angle error is only incidental.\n• Phase angle error is reduced by using low-loss, high-permeability cores.", sec=S)
P("The static error band of an instrument implies the",
  ["accuracy of an instrument", "irrepeatability of an instrument", "error caused when the pen is stopped at some deflection", "error introduced in low varying inputs"], 2,
  "As per the key, the static error band (in recorders) is the ==error caused when the pen stops at some deflection== instead of the true value — due to friction/dead band, the pen stays within a band around the true reading.", sec=S)
P("The major cause of creeping in an energy meter is",
  ["vibrations", "overcompensation for friction", "excessive voltage across the potential coil", "stray magnetic field"], 1,
  "Creeping = slow rotation of the disc with only the pressure coil energised (no load). Main cause: ==over-compensation for friction== (also overvoltage, vibration, stray fields).\n• Cure: two diametrically opposite holes in the disc, or a small iron vane.", sec=S)
P("The minimum number of wattmeters required to measure 3 phase, 3 wire balanced or unbalanced power is",
  ["1", "2", "3", "4"], 1,
  "Blondel's theorem: n-wire system needs (n − 1) wattmeters → 3-wire: ==2 wattmeters== (any load). 3-phase 4-wire: 3 wattmeters. A balanced load can be measured with 1 (×3).", sec=S)

S = EC
P("The impedance of each branch of a delta connected circuit is √3 Z. What will be the branch impedances of the equivalent star-connected circuit?",
  ["Z/√3, Z/√3, Z/√3", "2Z/√3, 2Z/√3, 2Z/√3", "3Z/√3, 3Z/√3, 3Z/√3", "4Z/√3, 4Z/√3, 4Z/√3"], 0,
  "Balanced Δ → Y: Z_{Y} = Z_{Δ}/3 = √3Z/3 = ==Z/√3== each.", sec=S)
P("The power readings of two wattmeters are +15 kW and −4 kW for a three phase load. If the supply voltage is a balanced 440 V, the true power drawn by the load is",
  ["60 kW", "11 kW", "19 kW", "3.75 kW"], 1,
  "P = W_{1} + W_{2} = 15 + (−4) = ==11 kW== (algebraic sum). The negative reading means pf < 0.5.", sec=S)
P("An unbalanced delta load is connected to a three phase supply with a line voltage of 240 V as in the figure (Z_{AB} = 25∠90° Ω, Z_{BC} = 15∠30° Ω, Z_{CA} = 20∠0° Ω). The effective values of the phase currents are",
  ["I_{AB} = 9.6 A, I_{BC} = 16 A, I_{CA} = 12 A", "I_{AB} = 13.6 A, I_{BC} = 22.6 A, I_{CA} = 17 A", "I_{AB} = 6.8 A, I_{BC} = 11.3 A, I_{CA} = 8.5 A", "I_{AB} = 16.6 A, I_{BC} = 27.7 A, I_{CA} = 20.8 A"], 0,
  "Each delta branch sees the full line voltage: I_{AB} = 240/25 = 9.6 A, I_{BC} = 240/15 = 16 A, I_{CA} = 240/20 = 12 A → ==9.6 A, 16 A, 12 A==. (Line currents are the phasor differences of these.)", fig=(37, 210, 612, 590, 802), sec=S)
P("In the given figure the switch K is first kept at position 1 and steady state is reached. At t = 0 the switch is moved to position 2. The currents in both cases are",
  ["10 A and 10e^{−40t}", "3.33 A and 3.33e^{−20t}", "10 A and 10e^{−20t}", "3.33 A and 3.33e^{−40t}"], 3,
  "Position 1: steady current = 100/(10 + 20) = 3.33 A (inductor is a short).\nPosition 2: the source is cut off and L discharges through 20 Ω: τ = L/R = 0.5/20 = 1/40 s → i = ==3.33e^{−40t} A==.", fig=(38, 342, 158, 662, 298), sec=S)
P("In the figure, find the expression for the current at t = 0^{+} following switching (opening of S). Assume steady state when S was closed (10 V source, r_{1} = 5 Ω in series with S, r_{2} = 1 Ω in parallel with L = 1 H).",
  ["2e^{−t} A", "3e^{−2t} A", "5e^{−3t} A", "2e^{−2t} A"], 0,
  "With S closed (steady state) L shorts r_{2}: i_{L} = 10/5 = 2 A.\nAfter S opens, L discharges through r_{2} = 1 Ω: τ = L/r_{2} = 1 s → i = ==2e^{−t} A==.", fig=(38, 300, 512, 715, 668), sec=S)
P("At the time of switching an inductor to a source, a current I_{0} was already flowing through the inductor. Then the inductor will behave as",
  ["an open circuit", "a short circuit", "a current source of I_{0} amperes", "a voltage source of V_{0} volts"], 2,
  "Inductor current cannot change instantly, so at t = 0^{+} it acts as a ==current source of I_{0}==. (With zero initial current it is an open circuit at t = 0^{+}; at steady state DC it is a short.)\n• A capacitor with initial voltage V_{0} acts as a voltage source.", sec=S)
P("The circuit shown in the figure is in steady state when the switch is closed at t = 0 (15 V source, 10 Ω in series, 15 mH inductor with the switch across it). Assuming ideal inductance, the current through the inductor at t = 0^{+} is",
  ["0.5 A", "1.5 A", "1 A", "0 A"], 1,
  "Before switching, L is a short in steady state: i_{L}(0^{−}) = 15/10 = 1.5 A. Closing the switch across L cannot change the inductor current instantly: ==i_{L}(0^{+}) = 1.5 A== (an ideal L shorted keeps circulating it).", fig=(39, 238, 162, 582, 312), sec=S)
P("A sinusoidal current has a peak value of 12 A. What is its average value?",
  ["24 A", "7.64 A", "8.48 A", "12 A"], 1,
  "Average (over a half cycle) = 2I_{m}/π = 0.637 × 12 = ==7.64 A==. (RMS = 12/√2 = 8.48 A; full-cycle average is zero.)", sec=S)
P("In a series R-L-C circuit, the voltage across the inductance will be maximum",
  ["at the resonant frequency", "just after the resonant frequency", "just before the resonant frequency", "just before and after the resonant frequency"], 1,
  "V_{L} = IωL keeps rising with ω a little beyond resonance, so V_{L} peaks ==slightly above f_{0}==; V_{C} peaks slightly below f_{0}. (For high Q both are very close to f_{0}.)", sec=S)
P("In a certain series RC circuit, V_{R} = 4 V and V_{C} = 6 V. What is the magnitude of the total voltage?",
  ["7.2 V", "4 V", "6 V", "52 V"], 0,
  "V_{R} and V_{C} are 90° apart: V = √(4^{2} + 6^{2}) = √52 = ==7.2 V== (not 10 V).", sec=S)

S = DP
P("Determine the PCM transmission data rate for a single-channel PCM system employing a sample rate of 8000 samples per second and an 8-bit compressed PCM code.",
  ["16 kbps", "64 kbps", "1 kbps", "8 kbps"], 1,
  "Bit rate = f_{s} × n = 8000 × 8 = ==64 kbps== (the standard telephone channel, DS0).\n• Minimum bandwidth ≈ R_{b}/2 = 32 kHz.", sec=S)
P("The bandwidth of pulse code modulation (PCM) depends on the following:\n(i) highest frequency of the analog signal\n(ii) lowest frequency of the analog signal\n(iii) number of bits of PCM\nWhich one is true?",
  ["(i)", "(ii)", "(i) and (iii)", "(iii)"], 2,
  "BW ≈ nf_{s}/2 with f_{s} ≥ 2f_{max}, so BW ≥ nf_{max}: it depends on the ==highest signal frequency and the number of bits== → (i) and (iii).\n• Each extra bit adds 6 dB SQNR but raises the bandwidth.", sec=S)
P("The ______ layer uses data compression to reduce the number of bits to be transmitted.",
  ["presentation", "data link", "network", "application"], 0,
  "The OSI ==presentation layer== (layer 6) handles translation, encryption and compression.\n• Layers: physical, data link, network, transport, session, presentation, application.", sec=S)
P("The ______ layer changes bits into electromagnetic signals.",
  ["physical", "data link", "transport", "presentation"], 0,
  "The ==physical layer== (layer 1) converts bits into electrical/optical/radio signals and defines cables, connectors and voltages.\n• Data link: framing and error control; transport: end-to-end delivery.", sec=S)
P("Determine the Z-transform of x(n) = (1 + n)u(n).",
  ["X(z) = 1/(1 − z^{−1})^{2}", "X(z) = 1/(1 + z^{+1})^{2}", "X(z) = 1/(1 − z^{−1})^{−2}", "X(z) = 1/(1 − z^{−1})"], 0,
  "u(n) ↔ 1/(1 − z^{−1}); nu(n) ↔ z^{−1}/(1 − z^{−1})^{2}.\nSum = [(1 − z^{−1}) + z^{−1}]/(1 − z^{−1})^{2} = ==1/(1 − z^{−1})^{2}==, ROC |z| > 1.", sec=S)
P("The number and types of machine cycles needed to execute PUSH PSW by an Intel 8085A microprocessor are",
  ["2: fetch and memory write", "3: fetch and 2 memory writes", "3: fetch and 2 memory reads", "3: fetch, memory read and memory write"], 1,
  "PUSH PSW: ==opcode fetch (6 T) + 2 memory writes== (A then flags onto the stack) = 3 machine cycles, 12 T-states.\n• POP: fetch + 2 memory reads (10 T).", sec=S)
P("The number of I/O pins in the 8255A is",
  ["8", "16", "24", "30"], 2,
  "Three 8-bit ports A, B, C = ==24 I/O lines== (port C can split into two 4-bit halves).", sec=S)
P("When high speed data transfer is required, which I/O technique is most widely used?",
  ["Memory mapped I/O", "I/O mapped I/O", "Status check I/O", "Direct Memory Access"], 3,
  "In ==DMA== the DMA controller (8257) takes over the buses (HOLD/HLDA) and moves blocks of data directly between memory and the I/O device without the CPU — the fastest method.", sec=S)
P("For the 8085 program below, the content of the accumulator after execution is:\n8000 MVI A, 45H\n8002 MOV B, A\n8003 STC\n8004 CMC\n8005 RAR\n8006 XRA B",
  ["00H", "45H", "67H", "E7H"], 2,
  "A = B = 45H. STC → CY = 1; CMC → CY = 0.\nRAR (through carry): 0100 0101 → 0010 0010 = 22H, CY = 1.\nXRA B: 22H ⊕ 45H = 0010 0010 ⊕ 0100 0101 = 0110 0111 = ==67H==.", sec=S)
P("In 8085 microprocessors, the signal used to insert a wait state is",
  ["READY", "ALE", "CLK (OUT)", "INTR"], 0,
  "When a slow device pulls ==READY== low, the 8085 inserts wait states (T_{w}) until READY goes high again.", sec=S)
P("Determine how many times the inner loop will be executed:\n      MOV R6, #200\nBACK: MOV R5, #100\nHERE: DJNZ R5, HERE\n      DJNZ R6, BACK\n      RET",
  ["100", "200", "20000", "300"], 2,
  "The inner DJNZ runs 100 times for each of the 200 outer passes: 200 × 100 = ==20000==.\n• Maximum count per 8-bit register = 256 (load 0), so nested loops are used for longer delays.", sec=S)

S = PE
P("In a DC chopper:\nI. The waveform of input voltage is continuous.\nII. The waveform of output voltage is discontinuous.\nIII. Per unit ripple current is maximum when duty cycle is 0.5.\nIV. The output can be controlled by PWM by varying the chopping period keeping T_{on} constant.\nWhich combination of statements is true?",
  ["I, II and III", "II, III and IV", "I, III and IV", "I, II and IV"], 0,
  "I, II, III are true (ripple ∝ α(1 − α), maximum at α = 0.5). IV is false: varying T with T_{on} fixed is frequency modulation; PWM keeps T fixed and varies T_{on}. → ==I, II and III==.", sec=S)
P("The latching current in the given circuit (100 V dc, 0.1 H in series with the thyristor) is 4 mA. The minimum width of the gate pulse required to properly turn on the thyristor is",
  ["6 μs", "4 μs", "2 μs", "1 μs"], 1,
  "With pure L, i = (V/L)t = 1000t A. Gate must stay until i reaches I_{L} = 4 mA: t = 0.004/1000 = ==4 μs==.\n• Latching current > holding current (typically 2–3 times).", fig=(43, 212, 492, 582, 632), sec=S)
P("A boost regulator has an input voltage of 5 V, an average output voltage of 15 V and an average load current of 0.5 A. The switching frequency is 25 kHz. If L = 150 μH and C = 220 μF, determine the inductor ripple current ΔI.",
  ["1 A", "1.5 A", "0.89 A", "0.99 A"], 2,
  "D = 1 − V_{s}/V_{o} = 2/3. ΔI = V_{s}D/(fL) = 5 × 0.667/(25000 × 150 × 10^{−6}) = 3.33/3.75 = ==0.89 A==.\n• Capacitor ripple ΔV_{c} = I_{a}D/(fC) = 0.5 × 0.667/(25000 × 220 × 10^{−6}) ≈ 60.6 mV.", sec=S)
P("A single phase full converter bridge is connected to an RLE load. The source has an rms voltage of 230 V and the average load current is 10 A. Find the firing angle for which power flows from the AC source to the DC load, with E = 120 V and R = 0.4 Ω.",
  ["29.31°", "72.72°", "53.21°", "45.62°"], 2,
  "Rectifier mode: V_{o} = E + I_{o}R = 120 + 10 × 0.4 = 124 V.\nV_{o} = (2V_{m}/π) cos α = (2√2 × 230/π) cos α = 207.1 cos α → cos α = 0.599 → α = ==53.2°==.\n• For inversion (power from DC to AC), E is reversed and α > 90°.", sec=S)
P("A single phase fully controlled bridge converter supplies an inductive load. Assuming the output current is virtually constant, determine the average output voltage if the supply voltage is 230 V and the firing angle is maintained at π/6 radians.",
  ["179.33 V", "126.80 V", "153.27 V", "143.86 V"], 0,
  "V_{o} = (2√2V/π) cos α = 207.1 × cos 30° = ==179.3 V==.\n• With a freewheeling diode or a semi-converter: V_{o} = (√2V/π)(1 + cos α).", sec=S)
P("A single phase half wave controlled rectifier is connected to a 240 V supply. The load resistance R = 10 Ω, L = 0.5 mH and firing angle α = 30°. Find the average output voltage.",
  ["50 V", "100 V", "150 V", "200 V"], 1,
  "L = 0.5 mH is negligible (X_{L} ≈ 0.16 Ω ≪ 10 Ω), so treat the load as resistive:\nV_{o} = (V_{m}/2π)(1 + cos α) = (339.4/2π)(1 + 0.866) ≈ ==100 V==.", sec=S)
P("A single phase semi-converter is supplying an RL load with a firing angle α. When the mode of operation is discontinuous, the conduction and freewheeling periods of each cycle are respectively",
  ["α − π, α", "α − π, α − β", "π − α, β", "π − α, β − π"], 3,
  "Thyristor pair conducts from α to π: ==π − α==. From π the freewheeling path carries the current until it dies at the extinction angle β: ==β − π==. Then the current stays zero until the next firing (discontinuous mode).", sec=S)
P("When the anode is positive with respect to the cathode with the gate circuit open, the SCR is said to be in the",
  ["forward blocking mode", "forward conduction mode", "reverse conduction mode", "reverse blocking mode"], 0,
  "Anode positive, no gate signal: J_{1} and J_{3} forward biased, J_{2} reverse biased → only a small leakage current flows: ==forward blocking==. It turns on with a gate pulse or if V_{AK} exceeds V_{BO}.", sec=S)

S = PS
P("The company which is responsible for the transmission of electrical energy is called a",
  ["Genco", "Transco", "Discom", "Retailco"], 1,
  "==Transco== = transmission company (e.g. TANTRANSCO). Genco: generation (TANGEDCO generation wing); Discom: distribution to consumers.", sec=S)
P("An energy audit strategy consists of",
  ["general considerations, preliminary studies and a detailed study", "a detailed study only", "general considerations only", "a preliminary study only"], 0,
  "An energy audit moves in stages: ==general considerations → preliminary (walk-through) audit → detailed audit== with measurements, savings and payback calculations.\n• Energy Conservation Act 2001 (BEE).", sec=S)
P("If the inductance and capacitance of a power system are respectively 1 H and 0.01 μF and the instantaneous value of the interrupted current is 10 A, then the voltage across the breaker contacts will be",
  ["50 kV", "57 kV", "60 kV", "100 kV"], 3,
  "Current chopping: ½Li^{2} = ½Cv^{2} → v = i√(L/C) = 10 × √(1/10^{−8}) = 10 × 10^{4} = ==100 kV==.\n• Restriking frequency f = 1/(2π√LC) ≈ 1.59 kHz.", sec=S)
P("The loss of excitation of a generator may result in",
  ["increased generator speed", "reduced generator speed", "constant generator speed", "zero generator speed"], 0,
  "Without field, the machine runs as an induction generator drawing reactive power from the grid, and its ==speed rises above synchronous speed== (overheating rotor). Loss-of-field (offset mho) relays trip it.", sec=S)
P("Assertion [A]: The bus admittance matrix (Y_{bus}) used in load-flow studies is a sparse matrix.\nReason [R]: The elements of Y_{bus} exhibit the physical interconnection of the nodes of the power system.",
  ["Both [A] and [R] are true and [R] is a correct explanation of [A]", "Both [A] and [R] are true but [R] is not a correct explanation of [A]", "[A] is true but [R] is false", "[A] is false but [R] is true"], 0,
  "Y_{ij} is non-zero only where buses i and j are directly connected; each bus connects to only a few others, so most entries are zero → sparse. ==Both true and R explains A==.", sec=S)
P("In a balanced three phase system, which of the following statements is true?\n(i) Positive sequence currents are zero\n(ii) Negative sequence currents are zero\n(iii) Zero sequence currents are zero",
  ["(i)", "(ii)", "(ii) and (iii)", "(i) and (ii)"], 2,
  "A balanced set is purely positive sequence: ==negative and zero sequence components are zero== → (ii) and (iii).\n• Zero sequence appears only with ground faults/unbalance and a path to ground.", sec=S)
P("If a 75 MVA, 10 kV synchronous generator has X_{d} = 0.4 pu, then its X_{d} value (in pu) to a base of 100 MVA, 11 kV is",
  ["5.78", "0.279", "0.412", "0.44"], 3,
  "Z_{new} = Z_{old} × (MVA_{new}/MVA_{old}) × (kV_{old}/kV_{new})^{2} = 0.4 × (100/75) × (10/11)^{2} = ==0.44 pu==.", sec=S)
P("In a three unit insulator string, the voltage across the lowest unit is 17.5 kV and the string efficiency is 84.28 %. The total voltage across the string will be",
  ["8.825 kV", "44.25 kV", "88.25 kV", "442.5 kV"], 1,
  "String efficiency η = V/(n × V_{lowest}) → V = 0.8428 × 3 × 17.5 = ==44.25 kV==.\n• The unit nearest the line carries the most voltage; guard rings and grading improve η.", sec=S)
P("Match the following:\n(a) Pin type insulator – 1. Used for low voltage overhead lines\n(b) Suspension type insulator – 2. Used at dead ends and anchor towers\n(c) Strain type insulator – 3. Used up to 80 kV (as per the key)\n(d) Shackle type insulator – 4. Flexibility of the line is improved",
  ["a-4, b-2, c-1, d-3", "a-1, b-3, c-2, d-4", "a-3, b-4, c-2, d-1", "a-2, b-1, c-3, d-4"], 2,
  "Pin → limited working voltage (3); suspension → hangs freely, so the line is flexible (4); strain → dead ends, sharp bends, anchor towers (2); shackle → LT distribution lines (1). ==a-3, b-4, c-2, d-1==.\n• In practice pin insulators are economical only up to about 33 kV.", sec=S)
P("Current density is higher at the surface of a conductor compared to the current density at its centre. This is called the",
  ["proximity effect", "skin effect", "Ferranti effect", "Coulomb's law"], 1,
  "==Skin effect==: in AC, the inner filaments link more flux and have higher reactance, so current crowds to the surface, raising effective resistance. It increases with frequency, conductor size and permeability; absent in DC.\n• Proximity effect: current crowding due to a nearby conductor.", sec=S)
P("A 3 phase alternator rated at 50 MVA, 22 kV has a synchronous reactance per phase of 5 pu on its own rating. The pu value of this reactance on a base of 100 MVA and 220 kV is",
  ["25 pu", "12.5 pu", "1 pu", "0.1 pu"], 3,
  "X_{new} = 5 × (100/50) × (22/220)^{2} = 5 × 2 × 0.01 = ==0.1 pu==.", sec=S)

S = CS
P("The open-loop transfer function of a feedback system is G(s)H(s) = K/[s(s + 4)(s^{2} + 4s + 20)]. The open loop poles of the system are\n(i) s = 0, s = −4\n(ii) s = −2 − j4 and s = −2 + j4\n(iii) s = −3 − j4 and s = −3 + j4\n(iv) s = −4 − j4 and s = −4 + j4",
  ["(i) and (iii) only", "(i) and (iv) only", "(i) and (ii) only", "(ii) and (iii) only"], 2,
  "s^{2} + 4s + 20 = 0 → s = −2 ± √(4 − 20) = −2 ± j4. Poles: 0, −4, −2 ± j4 → ==(i) and (ii)==.\n• Asymptote centroid = (0 − 4 − 2 − 2)/4 = −2; angles ±45°, ±135°.", sec=S)
P("The magnitude criterion of root locus is given by",
  ["the ratio of K × product of magnitudes of vectors to the open loop zeros to the product of magnitudes of vectors to the open loop poles must be equal to unity", "the ratio of the product of magnitudes of vectors to open loop poles and open loop zeros must be equal to unity", "the product of magnitudes of vectors to open-loop poles and zeros must be equal to unity", "the product of magnitudes of vectors to open-loop poles and zeros must be equal to zero"], 0,
  "|G(s)H(s)| = 1 → ==K ∏|s + z_{i}| / ∏|s + p_{j}| = 1==, used to find K at a point on the locus.\n• Angle criterion: ∠G(s)H(s) = ±180°(2q + 1) decides whether a point lies on the locus.", sec=S)
P("Phase margin is used to specify",
  ["absolute stability", "relative stability", "time response", "frequency response"], 1,
  "Gain and phase margins tell ==how far a stable system is from instability== (relative stability). PM ≈ 100ζ (degrees) for small ζ.\n• Absolute stability: Routh–Hurwitz / pole locations.", sec=S)
P("A unity (negative) feedback system has open loop transfer function G(s) = k/[s(s + 2)]. Calculate the value of gain k so that the closed loop system has a steady state unit ramp error of 0.1.",
  ["0.5", "10", "20", "100"], 2,
  "K_{v} = lim s→0 sG(s) = k/2. e_{ss} = 1/K_{v} = 2/k = 0.1 → k = ==20==.", sec=S)
P("The transfer function of a system is 100(1 + 0.25s)/(1 + 0.5s). The phase angles of the system at ω = 0 and ω = ∞ are",
  ["0° and 0°", "0° and 90°", "90° and −90°", "90° and 180°"], 0,
  "φ(ω) = tan^{−1}(0.25ω) − tan^{−1}(0.5ω). At ω = 0: 0°. At ω → ∞: 90° − 90° = 0°. ==0° and 0°== (it is a lag network: phase dips negative in between).", sec=S)
P("A signal flow graph is used to obtain the",
  ["observability of a system", "controllability of a system", "transfer function of a system", "stability of a system"], 2,
  "Using Mason's gain formula T = Σ P_{k}Δ_{k}/Δ, a signal flow graph gives the ==transfer function== directly, without block-diagram reduction.\n• Δ = 1 − Σ(loop gains) + Σ(products of two non-touching loops) − …", sec=S)
P("An open loop system represented by the transfer function G(s) = (s − 2)/[(s + 1)(s + 3)] is",
  ["unstable and of non minimum phase type", "unstable and of minimum phase type", "stable and of minimum phase type", "stable and of non minimum phase type"], 3,
  "Poles at −1 and −3 (left half) → ==stable==. Zero at s = +2 (right half) → ==non-minimum phase==.\n• Minimum phase: all poles and zeros in the left half plane.", sec=S)
P("The closed loop transfer function of a second order system is (s + 1)/[(s + 2)(s + 3)]. The output of the system for a step input of 5 is",
  ["−10/3 + (5/3)e^{−2t} + 5e^{−3t}", "8/6 + (9/2)e^{−2t} + (5/3)e^{−3t}", "5/6 + (5/2)e^{−2t} − (10/3)e^{−3t}", "9/2 + (5/3)e^{−2t} + (8/6)e^{−3t}"], 2,
  "C(s) = 5(s + 1)/[s(s + 2)(s + 3)].\nResidues: at 0 → 5/6; at −2 → 5(−1)/[(−2)(1)] = 5/2; at −3 → 5(−2)/[(−3)(−1)] = −10/3.\nc(t) = ==5/6 + (5/2)e^{−2t} − (10/3)e^{−3t}== (steady state value 5/6; c(0) = 0 ✓).", sec=S)
P("The transfer function x_{1}(s)/x_{2}(s) for the given mechanical system (spring k_{1} from the wall to point x_{1}; spring k_{2} in parallel with damper f between x_{1} and the end x_{2}) is",
  ["(k_{2} + sf)/(k_{1} + k_{2} + sf)", "(k_{1} + sf)/(k_{1} + k_{2} + sf)", "(k_{1} + k_{2} + sf)/(k_{1} + k_{2})", "(k_{1} + k_{2} + sf)/(k_{1} + sf)"], 0,
  "The same force passes through both parts: (k_{2} + fs)(x_{2} − x_{1}) = k_{1}x_{1}.\n→ x_{1}(k_{1} + k_{2} + fs) = (k_{2} + fs)x_{2} → ==x_{1}/x_{2} = (k_{2} + sf)/(k_{1} + k_{2} + sf)==.", fig=(50, 350, 432, 630, 582), sec=S)
P("Consider a type-1 system with open loop transfer function G(s) = k/[s(s + 1)(s + 4)] with damping ratio ζ = 0.5 and settling time t_{s} = 10 s. Find the undamped natural frequency.",
  ["0.5 rad/s", "0.7 rad/s", "0.8 rad/s", "0.6 rad/s"], 2,
  "2 % settling time t_{s} = 4/(ζω_{n}) → ω_{n} = 4/(0.5 × 10) = ==0.8 rad/s==.\n• 5 % criterion: t_{s} = 3/(ζω_{n}).", sec=S)

S = EMF
P("Assertion [A]: A capacitor can store charge.\nReason [R]: The plates of the condenser are conductive.",
  ["Both [A] and [R] are true and [R] is a correct explanation of [A]", "Both [A] and [R] are true but [R] is not a correct explanation of [A]", "[A] is true but [R] is false", "[A] is false but [R] is true"], 1,
  "Both are true, but a capacitor stores charge because of the ==insulating dielectric between the plates== (charges collect on the plates and cannot cross), not merely because the plates conduct → ==B==.\n• Energy W = ½CV^{2}, stored in the electric field.", sec=S)
P("A capacitor is made with a dielectric having ε_{r} = 1.98 and a dielectric breakdown strength of 40 kV/cm (ε_{0} = 8.8 pF/m). The capacitor plates have a length of 60 cm and a width of 30 cm. The maximum electric charge in the capacitor is",
  ["8.232 μC", "4.862 μC", "12.545 μC", "10.46 μC"], 2,
  "Q = DA = ε_{0}ε_{r}E_{max}A = 8.8 × 10^{−12} × 1.98 × 4 × 10^{6} × (0.6 × 0.3) = ==12.545 μC== (independent of the plate gap).", sec=S)
P("A wire of length L is bent in the form of a circular loop and a current is passed through the loop. The magnetic field induction at the centre of the loop is B. Find the current passing through the loop.",
  ["BπL/μ_{0}", "BL/(πμ_{0})", "Bπ/(Lμ_{0})", "BL/π"], 1,
  "B = μ_{0}I/(2r), with 2πr = L → r = L/2π. B = μ_{0}Iπ/L → ==I = BL/(πμ_{0})==.\n• Field on the axis: B = μ_{0}Ir^{2}/[2(r^{2} + x^{2})^{3/2}].", sec=S)
P("A multilayer coil of 3000 turns of fine wire is 10 mm long and has a winding thickness of 5 mm. If the coil carries a current of 5 mA, the mmf generated is",
  ["750 AT", "15 AT", "600 AT", "5000 AT"], 1,
  "MMF = NI = 3000 × 5 × 10^{−3} = ==15 AT==. (The length and thickness are not needed for mmf.)", sec=S)
P("The divergence of a vector in rectangular coordinates is div A = ∇·A = ∂A_{x}/∂x + ∂A_{y}/∂y + ∂A_{z}/∂z. The operator ∇ is",
  ["∂/∂x + ∂/∂y + ∂/∂z", "(∂/∂x)a_{x} + (∂/∂y)a_{y} + (∂/∂z)a_{z}", "both (A) and (B)", "zero"], 1,
  "Del is a ==vector operator: ∇ = a_{x}∂/∂x + a_{y}∂/∂y + a_{z}∂/∂z==. Used as ∇V (gradient), ∇·A (divergence), ∇ × A (curl), ∇^{2} (Laplacian).", sec=S)
P("Match List I with List II:\n(a) Gauss's law – 1. ∇·D = ρ\n(b) Ampere's law – 2. ∇ × E = −∂B/∂t\n(c) Faraday's law – 3. S = E × H\n(d) Poynting vector – 4. ∇ × H = J_{c} + ∂D/∂t\n5. F = q(E + v × B)",
  ["a-1, b-2, c-4, d-3", "a-3, b-5, c-2, d-1", "a-1, b-4, c-2, d-3", "a-3, b-2, c-4, d-1"], 2,
  "Gauss → ∇·D = ρ (1); Ampere (with Maxwell's displacement current) → (4); Faraday → (2); Poynting vector → S = E × H (3). ==a-1, b-4, c-2, d-3==. (5 is the Lorentz force.)", sec=S)
P("Gauss's law is an alternative statement of",
  ["Stokes' theorem", "Coulomb's law", "Faraday's law", "Green's theorem"], 1,
  "Gauss's law (ψ = Q_{enc}) is equivalent to ==Coulomb's law== — either can be derived from the other for static charges.\n• Divergence theorem: ∮A·ds = ∫∇·A dv; Stokes: ∮A·dl = ∫(∇ × A)·ds.", sec=S)
