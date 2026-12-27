# TNPSC CTSE (Non-Interview Posts) 2024 Paper II, EEE (Code 400). P(question, options in order, answer index, explanation, fig, sec).
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")


S = RE
P("A fuel cell is basically",
  ["an electro-mechanical energy conversion device", "an electro-chemical energy conversion device", "an electro-static energy conversion device", "a thermo-electric energy conversion device"], 1,
  "A fuel cell converts the chemical energy of a fuel (H_{2}) and oxidant (O_{2}) ==directly into electricity by electrochemical reactions== — no combustion, so it is not Carnot limited.", sec=S)
# Q2 skipped: same question as 2018 Q188.
P("Supercapacitors are suitable for ______ applications.",
  ["high power density", "low power density", "back up power", "high energy density"], 0,
  "Supercapacitors (ultracapacitors) give ==very high power density== (fast charge/discharge, 10^{5}+ cycles) but low energy density compared with batteries.", sec=S)
P("Fuel cell performance is not limited by the",
  ["1st law of thermodynamics", "2nd law of thermodynamics (Carnot limit)", "3rd law of thermodynamics", "4th law of thermodynamics"], 1,
  "A fuel cell is not a heat engine, so it is ==not limited by the Carnot efficiency (2nd law)==. Ideal efficiency = ΔG/ΔH ≈ 83 % for H_{2}–O_{2}.", sec=S)
P("Consider a 12 V battery with a charge capacity of 150 Ah. Find the current given by the battery if it is discharged in 5 hours.",
  ["36 A", "30 A", "180 A", "18.75 A"], 1,
  "I = Ah/h = 150/5 = ==30 A==. Stored energy = 12 × 150 = 1.8 kWh.", sec=S)
P("Choose the right one. The efficiency range of fuel cells (SOFC) of size 5 kW – 3 MW is",
  ["33 % – 37 %", "45 % – 65 %", "34 % – 36 %", "40 % – 50 %"], 1,
  "Solid oxide fuel cells (≈ 800–1000 °C, ceramic electrolyte) give about ==45–65 %== electrical efficiency (up to ≈ 85 % with heat recovery).\n• PEMFC ≈ 40–60 %, PAFC ≈ 40 %, MCFC ≈ 45–50 %.", sec=S)
P("The ideal or maximum theoretical efficiency (also called the power coefficient) of a wind turbine can be defined as the ratio of",
  ["power output from wind machine / power available in wind", "power available in wind / power output from wind machine", "speed of the rotor tip / free wind speed", "free wind speed / speed of the rotor tip"], 0,
  "C_{p} = ==P_{turbine}/P_{wind}== = P/(½ρAV^{3}); Betz maximum 0.593. Rotor tip speed/wind speed is the tip speed ratio.", sec=S)
P("Local winds are caused by (i) differential heating of land and water bodies (ii) differential heating of plains and mountains. Choose the correct answer.",
  ["Both (i) and (ii) are correct", "(i) only correct", "(ii) only correct", "Both (i) and (ii) are not correct"], 0,
  "==Both==: land–sea breezes come from land/water heating differences; mountain–valley breezes from slopes heating and cooling faster than plains.", sec=S)
P("In remote areas of Jammu and Kashmir and border districts of Arunachal Pradesh, which of the following power plants are the only source of energy?",
  ["PV – Diesel", "Micro hydel – PV", "Biomass – Diesel", "Solar – Biomass"], 1,
  "As per the key, ==micro hydel – PV== hybrids: these hilly regions have many small streams and good sunlight but no grid connection.", sec=S)
P("In a wind turbine the radius of the rotor is 3 m and it has 24 blades, each 0.35 m wide. The solidity is",
  ["54.6 %", "34.6 %", "64.6 %", "44.6 %"], 3,
  "Solidity (circumferential) = Nb/(2πR) = 24 × 0.35/(2π × 3) = 8.4/18.85 = ==44.6 %== — a high-solidity multi-blade (water pumping) rotor.", sec=S)
P("Wind speed is 10 m/s at standard atmospheric pressure and the air density is 1.226 kg/m^{3}. Find the total power density in the wind stream.",
  ["800 W/m^{2}", "700 W/m^{2}", "613 W/m^{2}", "713 W/m^{2}"], 2,
  "P/A = ½ρV^{3} = 0.5 × 1.226 × 1000 = ==613 W/m^{2}==. Maximum extractable (Betz) = 0.593 × 613 = 363 W/m^{2}.", sec=S)
P("The maximum value of the power coefficient in a wind turbine is",
  ["0.693", "0.593", "0.493", "0.395"], 1,
  "Betz limit C_{p,max} = 16/27 = ==0.593==, reached when the downstream speed is V/3 (axial induction factor a = 1/3).", sec=S)
P("The wind power in a wind mill is directly proportional to the",
  ["wind velocity", "cube of wind velocity", "square of area", "square of wind velocity"], 1,
  "P = ½ρAV^{3} → ∝ ==V^{3}== (and ∝ area, i.e. the square of rotor diameter). Doubling wind speed gives 8 × power.", sec=S)
P("A solar cell (0.9 cm^{2}) receives solar radiation with photons of 1.8 eV energy at an intensity of 0.9 mW/cm^{2}. Measurements show an open-circuit voltage of 0.6 V, short circuit current of 10 mA/cm^{2}, and the maximum (power point) current is 50 % of the short circuit current. The efficiency of the cell is 25 %. Calculate the fill factor.",
  ["1.124", "0.0375", "2.578", "3.421"], 1,
  "P_{max} = η × P_{in} = 0.25 × 0.9 = 0.225 mW/cm^{2}.\nFF = P_{max}/(V_{oc}J_{sc}) = 0.225/(0.6 × 10) = ==0.0375==.\n• FF must be < 1 (typically 0.7–0.85 for good cells) — that rules out options A, C, D at once.", sec=S)
P("The solar energy reaching per m^{2} of the earth's atmosphere (solar constant) is",
  ["0.36 kW", "1.36 kW", "2.36 kW", "3.36 kW"], 1,
  "Solar constant ≈ ==1.36 kW/m^{2}== (1361–1367 W/m^{2}) outside the atmosphere; about 1 kW/m^{2} reaches the ground at noon on a clear day.", sec=S)
P("How much electrical energy does a 1.5 kW solar panel, working at full capacity, produce in 5 hours?",
  ["1.5 kWh", "7.5 kWh", "5 kWh", "75 kWh"], 1,
  "E = P × t = 1.5 × 5 = ==7.5 kWh== (units).", sec=S)
P("The total energy that can be stored in a capacitor is given by (V = volume of dielectric, ε = permittivity, E = electric field strength)",
  ["VεE^{2}", "½VεE^{2}", "½V^{2}εE", "V^{2}εE"], 1,
  "Energy density = ½εE^{2} J/m^{3} → total ==W = ½εE^{2} × volume== (= ½CV^{2}).", sec=S)
P("The angle made by a plane surface with the horizontal is called the",
  ["slope", "altitude angle", "zenith angle", "hour angle"], 0,
  "==Slope (tilt) angle β==. Altitude angle: sun's height above the horizon; zenith angle = 90° − altitude; hour angle: 15° per hour from solar noon.", sec=S)
P("The three main regions of the solar spectrum are",
  ["ultraviolet, visible and infrared", "ultraviolet, spectral and gamma", "visible, spectral and X ray", "infrared, spectral and microwave"], 0,
  "Solar spectrum: ==UV (≈ 7 %), visible (≈ 47 %), infrared (≈ 46 %)== of the energy; peak near 0.5 μm.", sec=S)
P("An instrument which measures global or diffuse radiation on a horizontal surface is called a",
  ["pyranometer", "pyrheliometer", "sunshine recorder", "solar radiator"], 0,
  "==Pyranometer==: global (or diffuse, with a shading ring) radiation on a horizontal surface. Pyrheliometer: direct beam radiation (tracks the sun). Sunshine recorder (Campbell–Stokes): hours of bright sunshine.", sec=S)

S = PE
P("A three phase squirrel cage induction motor develops a torque of 1500 synchronous watts at 50 Hz and 1440 rpm (synchronous speed 1500 rpm). If the motor frequency is now increased to 75 Hz using constant power mode, determine the new value of torque developed by the motor at constant slip.",
  ["750 sync. watts", "900 sync. watts", "1000 sync. watts", "1150 sync. watts"], 2,
  "Constant power region (above base speed): T ∝ 1/f → T = 1500 × 50/75 = ==1000 synchronous watts==.", sec=S)
P("A 3φ, 400 V, 50 Hz, 6 pole, star connected round rotor synchronous motor's speed is lowered keeping V/f constant and maintaining unity power factor. For operation at 600 rpm, the supply voltage will be",
  ["240 V", "400 V", "230 V", "800 V"], 0,
  "N_{s} = 120f/P → f = 600 × 6/120 = 30 Hz. V/f constant: V = 400 × 30/50 = ==240 V==.", sec=S)
P("A separately excited dc motor is fed from a 500 V dc source through a one quadrant chopper. R_{a} = 0.1 Ω and armature current is 200 A. The voltage and torque constants are 1.4 V/A-rad/s and 1.4 Nm/A^{2}. The field current is 2 A and the duty cycle of the chopper is 0.5. Find the speed of the motor.",
  ["770.20 rpm", "774.62 rpm", "756.83 rpm", "784.38 rpm"], 3,
  "V_{a} = 0.5 × 500 = 250 V; E_{b} = 250 − 200 × 0.1 = 230 V.\nKφ = 1.4 × I_{f} = 2.8 V/(rad/s) → ω = 230/2.8 = 82.14 rad/s → N = 82.14 × 60/2π = ==784.4 rpm==.", sec=S)
P("In V/f speed control, at low speed the maximum torque capability of the motor",
  ["reduces due to stator resistance drop", "remains constant", "increases", "becomes zero"], 0,
  "At low frequency the stator I R drop becomes a large part of V, so air-gap flux and hence T_{max} ==fall==. Remedy: voltage boost (IR compensation) at low speed.", sec=S)
P("When the generated energy is supplied back to the source, the braking is called",
  ["dynamic braking", "regenerative braking", "reverse current braking", "resistive braking"], 1,
  "==Regenerative braking==: E > V, energy returned to the supply (most efficient). Dynamic/rheostatic: energy burnt in a resistor. Plugging: supply reversed.", sec=S)
P("A boost converter with a 20 kHz switching frequency is operating with a 50 % duty cycle. The connected load is 7 Ω. Determine the value of critical inductance so that the current i_{L} is continuous.",
  ["21.9 μH", "19.5 μH", "15.7 μH", "24.8 μH"], 0,
  "Boost: L_{c} = D(1 − D)^{2}R/(2f) = 0.5 × 0.25 × 7/(2 × 20000) = ==21.9 μH== (the paper prints μF).\n• Buck: L_{c} = (1 − D)R/(2f).", sec=S)
P("The RMS output voltage equation of a multiple pulse width modulated inverter is",
  ["V_{s}(d/π)^{1/2}", "V_{s}(π/d)^{1/2}", "V_{s}(π/2d)^{1/2}", "V_{s}(2d/π)^{1/2}"], 3,
  "As per the key, ==V_{0} = V_{s}√(2d/π)== (for two pulses per half cycle each of width d).\n• In general, with p pulses of width d per half cycle: V_{0} = V_{s}√(pd/π); single pulse: V_{s}√(d/π).", sec=S)
P("In a PWM inverter, f_{0} and f are the frequencies of the carrier and reference signals respectively. The number of pulses per half cycle is",
  ["N = f/f_{0}", "N = f/(2f_{0})", "N = f_{0}/(2f)", "N = f_{0}/f"], 2,
  "Pulses per cycle = f_{carrier}/f_{ref} → per half cycle ==N = f_{0}/(2f)==.", sec=S)
P("The most efficient method of controlling the output voltage of an inverter is",
  ["pulse-width modulation control", "series inverter control", "external control of AC output voltage", "external control of DC input voltage"], 0,
  "==PWM within the inverter== controls voltage without extra converters and also pushes harmonics to high frequency (easy to filter).", sec=S)
P("A step up chopper is operated with constant duty cycle D. If V_{o} is the DC output voltage and V_{s} is the input voltage, the ratio V_{o}/V_{s} will be",
  ["1 − D", "D", "D/(1 − D)", "1/(1 − D)"], 3,
  "Boost: V_{o} = ==V_{s}/(1 − D)==. Buck: D; buck-boost: D/(1 − D).", sec=S)
P("A 1φ, 220 V, 1 kW heater is connected to a half wave controlled rectifier fed from a 220 V, 50 Hz ac supply. When the firing angle α = 90°, the power absorbed by the heater will be nearly",
  ["1000 W", "750 W", "500 W", "250 W"], 3,
  "Half wave: V_{rms}^{2} = (V_{m}^{2}/4π)[(π − α) + sin 2α/2]. At α = 90°: V_{rms}^{2} = V_{m}^{2}/8 = V_{s}^{2}/4.\nP = 1000/4 = ==250 W==. (α = 0: 500 W.)", sec=S)
P("The value of the voltage ripple factor of a single phase full wave mid point rectifier is",
  ["1.211", "0.482", "0.8106", "0.672"], 1,
  "Full wave: FF = 1.11 → RF = √(FF^{2} − 1) = ==0.482==. Half wave: FF 1.57, RF 1.21.", sec=S)
P("A single phase half wave ac voltage controller feeds a load R = 20 Ω from 230 V, 50 Hz. The firing angle of the thyristor is 45°. Determine the RMS value of the output voltage.",
  ["224.682 V", "232 V", "220.32 V", "192 V"], 0,
  "Half wave controller (SCR + antiparallel diode): V_{o} = V_{s}√{(1/2π)[2π − α + sin 2α/2]}.\n= 230√[(6.283 − 0.785 + 0.5)/6.283] = 230 × 0.977 = ==224.7 V==.", sec=S)
P("The ratio of the RMS value of output voltage to the DC value of output voltage in an AC to DC converter is called the",
  ["ripple factor", "rectifier efficiency", "form factor", "utilization factor"], 2,
  "==Form factor== FF = V_{rms}/V_{dc}. Ripple factor = V_{ac}/V_{dc} = √(FF^{2} − 1).", sec=S)
P("The single phase full converter bridge with RLE load behaves like a line commutated inverter when the firing angle delay α is",
  ["α > 180°", "α > 90°", "α < 90°", "α = 90°"], 1,
  "V_{dc} = (2V_{m}/π) cos α becomes negative for ==α > 90°==, so power flows from the dc source (E) to the ac supply — inversion (needs a suitable E and continuous current).", sec=S)
P("A MOSFET rated for 12 A carries the periodic current shown (12 A for 0 to π, zero for π to 2π). The on-state resistance is 0.2 Ω. The average on-state loss is",
  ["14.4 W", "28.4 W", "30 W", "3 W"], 0,
  "I_{rms}^{2} = 12^{2} × 0.5 = 72 A^{2} → P = I_{rms}^{2}R_{DS(on)} = 72 × 0.2 = ==14.4 W==.", fig=(11, 285, 605, 585, 708), sec=S)
P("In the figure (source 300 sin ωt, diode D, 10 Ω and a 100 V battery in series), the PIV required for the diode is",
  ["300 V", "100 V", "200 V", "400 V"], 3,
  "At the negative peak the source (−300 V) and the battery (100 V) add across the reverse-biased diode: PIV = 300 + 100 = ==400 V== (a battery charger circuit).", fig=(12, 300, 205, 560, 332), sec=S)
P("Choose the correct statement.",
  ["MOSFET is an uncontrolled device", "MOSFET is a voltage controlled device", "MOSFET is a current controlled device", "MOSFET is a temperature controlled device"], 1,
  "MOSFET (and IGBT) are ==voltage controlled== — the insulated gate draws almost no steady current. BJT is current controlled; diode is uncontrolled.", sec=S)
P("The main advantage of the IGBT over the SCR in power electronics is",
  ["reduced weight", "self commutating capability", "very high reliability", "self cooling property"], 1,
  "An IGBT can be ==turned OFF by its gate (self-commutating)==, so no forced-commutation circuit is needed; an SCR, once on, needs its current reduced below holding current.\nNote: the copy's tick is on (C), but the textbook main advantage is self commutation (B).", sec=S)
P("The insulated gate bipolar transistor (IGBT) structure is a",
  ["P-N-P structure connected by a MOS gate", "N-P-N structure connected by a MOS gate", "P-N-P-N structure connected by a MOS gate", "N-P-N-P structure connected by a MOS gate"], 2,
  "An IGBT has four layers (==P+ collector – N drift – P body – N+ emitter, i.e. PNPN==) with a MOS gate; it combines MOSFET gate drive with BJT-like low conduction loss. (The parasitic thyristor must not latch.)", sec=S)

S = PS
P("The purpose of the Meter Service Provider (MSP) in electricity deregulation is",
  ["to install the energy meters at the consumer premises", "to maintain the energy meters at the consumer premises", "to install and maintain energy meters at the consumer premises", "to collect the energy meter data"], 2,
  "In a deregulated market the MSP ==installs and maintains== the meters; a separate Meter Data Management agent reads and collects the data.", sec=S)
P("The energy quality index can be defined as the ratio of",
  ["energy loss / energy input", "energy availability of output / energy availability of input", "energy availability of input / energy availability of output", "energy input / energy output"], 1,
  "Energy (exergy) quality index = ==availability (exergy) of output/availability of input== — a second-law efficiency.", sec=S)
P("The steady state stability limit of a synchronous generator can be increased by",
  ["increasing its reactance", "increasing its moment of inertia", "increasing its excitation", "decreasing its reactance"], 2,
  "P_{max} = EV/X: it rises with ==higher excitation E== (key) — and also with lower X (D is also true). Inertia affects transient, not steady-state, stability.", sec=S)
P("Consider the following statements. A differential relay used for 3-phase transformer protection must avoid maloperation due to\n(1) saturation of current transformers\n(2) mismatching of the current ratio of the current transformers\n(3) difference in connections on both sides of the power transformer\n(4) current setting multipliers",
  ["(1) and (4) are correct", "(1) and (2) are correct", "(1), (2) and (3) are correct", "(2), (3) and (4) are correct"], 1,
  "As per the key, ==(1) and (2)== — the percentage bias (restraint) of the relay takes care of CT saturation and CT ratio mismatch (and tap-changing).\nThe star–delta phase shift (3) is handled by connecting the CTs the other way (delta on the star side), not by the relay setting.", sec=S)
P("It is possible to design a station so that the faults that develop are mostly earth faults. Such a station is protected by",
  ["differential protection", "distance protection", "fault bus protection", "over current protection"], 2,
  "==Fault bus (frame leakage) protection==: all switchgear frames are insulated from earth and bonded to a 'fault bus' earthed through a CT, so any fault to the frame (earth fault) trips the bus.", sec=S)
P("An impedance relay is a",
  ["voltage restrained over current relay", "voltage restrained directional relay", "current restrained directional relay", "current restrained over-voltage relay"], 0,
  "Impedance relay: operating torque from current, restraining torque from voltage — a ==voltage-restrained overcurrent relay==; it operates when V/I < set Z. Circle centred at the origin on the R-X plane (non-directional).", sec=S)
P("The impedance per phase of a 3 phase transmission line on a base of 100 MVA, 100 kV is 2 pu. The value of this impedance on a base of 400 MVA and 400 kV would be",
  ["1.5 pu", "1.0 pu", "0.5 pu", "0.25 pu"], 2,
  "Z_{new} = 2 × (400/100) × (100/400)^{2} = 2 × 4/16 = ==0.5 pu==.", sec=S)
P("The zero sequence current of a generator for a line to ground fault is j2.4 pu. The current through the neutral during the fault is",
  ["j2.4 pu", "j0.8 pu", "j7.2 pu", "j0.24 pu"], 2,
  "I_{n} = 3I_{0} = 3 × j2.4 = ==j7.2 pu== (also equal to the fault current I_{f} for an LG fault).", sec=S)
P("The Gauss-Seidel iterative method can be used for solving a set of",
  ["linear differential equations only", "linear algebraic equations only", "both linear and nonlinear algebraic equations", "both linear and nonlinear differential equations"], 2,
  "Gauss–Seidel solves ==both linear and nonlinear algebraic equations== iteratively — that is exactly how it is used for the (nonlinear) load flow equations.\nNote: the copy's tick is on 'linear algebraic only', but load flow itself is nonlinear, so (C) is correct.", sec=S)
P("A balanced three phase load is supplied from a 3φ supply. The contact in line c of the triple pole switch fails to connect when switched on. If the line currents in lines a and b record 25 A each, the positive sequence component of the current is",
  ["14.4∠30° A", "25.0∠−30° A", "14.4∠−30° A", "25.0∠30° A"], 2,
  "I_{c} = 0, I_{b} = −I_{a} (I_{a} = 25∠0°).\nI_{1} = (I_{a} + aI_{b})/3 = I_{a}(1 − a)/3 = 25 × √3∠−30°/3 = ==14.4∠−30° A==. I_{0} = 0, I_{2} = 14.4∠30° A.", fig=(16, 235, 282, 632, 428), sec=S)
P("The bus admittance matrix of the network shown (0.1 pu from the reference to bus 1, 0.2 pu between bus 1 and bus 2; per unit impedances) is",
  ["[0.3 −0.2; −0.2 0.2]^{−1}", "[0.3 0.2; 0.2 0.2]", "[0.3 −0.2; −0.2 0.2]", "[15 −5; −5 5]"], 3,
  "y_{10} = 1/0.1 = 10, y_{12} = 1/0.2 = 5.\nY_{11} = 10 + 5 = 15, Y_{22} = 5, Y_{12} = Y_{21} = −5 → ==[15 −5; −5 5]==.\n• Option A is Z_{bus}^{−1}: Z_{bus} = [0.1 0.1; 0.1 0.3] — not [0.3 −0.2; −0.2 0.2].", fig=(16, 245, 632, 585, 752), sec=S)
P("The surge impedance of a 3 phase 400 kV transmission line is 400 Ω. The surge impedance loading is",
  ["400 MW", "100 MW", "1600 MW", "200 MW"], 0,
  "SIL = V_{L}^{2}/Z_{c} = 400^{2}/400 = ==400 MW==. At SIL the line is flat (no net reactive power).", sec=S)
P("The breakdown strength of air at a barometric pressure of 760 mm and temperature of 25 °C is",
  ["19 kV/cm (max)", "30.4 kV/cm (max)", "33 kV/cm (max)", "30 kV/cm (max)"], 3,
  "Dielectric strength of air at NTP (76 cm Hg, 25 °C) g_{0} = ==30 kV/cm peak== (21.1 kV/cm rms) — used in the corona formulae.", sec=S)
P("When bundled conductors are used in place of single conductors, the effective inductance and capacitance will respectively",
  ["increase and decrease", "decrease and increase", "decrease and remain unaffected", "increase and remain unaffected"], 1,
  "Bundling raises the GMR (self-GMD) → L ==decreases, C increases==; so Z_{c} falls, SIL rises, and corona/radio interference are reduced.", sec=S)
P("HVDC transmission lines are more economical for",
  ["short distance transmission", "long distance transmission", "any distance transmission", "interconnected systems"], 1,
  "Terminal stations are costly but dc lines are cheaper per km, so HVDC pays beyond the ==break-even distance (≈ 500–800 km overhead, ≈ 50 km cable)==.", sec=S)
P("Which of the following statements is false?\n(i) Glass insulators are mainly used for EHV AC and DC systems\n(ii) Moisture condensation is less likely on the surface of glass insulators, causing lower leakage current\n(iii) Leakage current is higher in synthetic insulators\n(iv) Synthetic insulators are cheaper and have applications in bushings only",
  ["Only (ii)", "(ii) and (iv)", "(i) and (ii)", "(ii) and (iii)"], 0,
  "As per the key, ==(ii)==: moisture condenses MORE easily on glass, so its surface leakage is higher — that is the main drawback of glass.\nStrictly, (iii) and (iv) are also doubtful: polymer (synthetic) insulators are hydrophobic with low leakage and are widely used as line insulators, not only bushings.", sec=S)
P("If the discharge is 1 m^{3}/s and the head of water is 1 m, the power generated by the alternator (assume 100 % efficiency of generator and turbine) will be",
  ["10 kW", "73/75 kW", "736/75 kW", "100 kW"], 2,
  "P = ρgQH = 1000 × 9.81 × 1 × 1 = 9.81 kW = ==736/75 kW== (from P = 0.736 × 1000QH/75 kW, i.e. 1000QH/75 metric hp).", sec=S)
P("Two alternators each having 4 % speed regulation are working in parallel. Alternator 1 is rated for 12 MW and alternator 2 for 8 MW. When the total load is 10 MW, the loads shared by alternators 1 and 2 respectively would be",
  ["4 MW and 6 MW", "6 MW and 4 MW", "5 MW and 5 MW", "100 MW and zero"], 1,
  "Equal % droop → load shared in proportion to ratings: 10 × 12/20 = ==6 MW== and 10 × 8/20 = ==4 MW==.", sec=S)
P("The economiser in a thermal power plant is used to heat",
  ["air", "feed water", "steam", "fuel"], 1,
  "The economiser uses flue gas heat to pre-heat the ==boiler feed water==. Air preheater heats combustion air; superheater/reheater heat steam.", sec=S)
P("A generating station has a maximum demand of 10,000 kW and the daily load is: 11 PM–6 AM: 2000 kW; 6–8 AM: 3500 kW; 8 AM–12 noon: 8000 kW; 12 noon–1 PM: 3000 kW; 1–5 PM: 7500 kW; 5–7 PM: 8500 kW; 7–9 PM: 10000 kW; 9–11 PM: 4500 kW. Find the load factor.",
  ["48 %", "50 %", "55 %", "58 %"], 2,
  "Energy = 2000×7 + 3500×2 + 8000×4 + 3000×1 + 7500×4 + 8500×2 + 10000×2 + 4500×2 = 132000 kWh.\nAverage = 132000/24 = 5500 kW → LF = 5500/10000 = ==55 %==.", sec=S)

S = CS
P("The A matrix in Ẋ = AX for the system described by the differential equation ÿ + 2ẏ + 3y = 0 is",
  ["[1 0; −2 −1]", "[1 0; −1 −2]", "[0 1; −2 −1]", "[0 1; −3 −2]"], 3,
  "x_{1} = y, x_{2} = ẏ → ẋ_{1} = x_{2}, ẋ_{2} = −3x_{1} − 2x_{2} → A = ==[0 1; −3 −2]== (companion form: last row = −a_{0}, −a_{1}).", sec=S)
P("The transfer function of a PI controller is",
  ["K_{p} + K_{i}s", "K_{p} + K_{i}/s", "K_{p}/s + K_{i}s", "K_{p}s + K_{i}/s"], 1,
  "PI: ==K_{p} + K_{i}/s== (adds a pole at origin → raises type, removes step error). PD: K_{p} + K_{d}s; PID: K_{p} + K_{i}/s + K_{d}s.", sec=S)
P("The characteristic equation of a third order system is s^{3} + 2s^{2} + 4s + K = 0. For the system to be stable, the value of gain K should be",
  ["0 < K < 8", "0 < K < 4", "2 < K < 8", "0 < K < 2"], 0,
  "Routh: s^{1} row = (2 × 4 − K)/2 > 0 → K < 8; s^{0}: K > 0 → ==0 < K < 8==. At K = 8: oscillation at ω = 2 rad/s.", sec=S)
P("The necessary condition for a system to be stable:\nI: All the coefficients of the characteristic equation should be present\nII: All the coefficients of the characteristic equation should be positive\nChoose the correct answer.",
  ["Statements I and II are true", "Statement I is true but II is false", "Statement I is false but II is true", "Statements I and II are false"], 0,
  "Necessary (not sufficient) condition: ==all coefficients present and of the same sign==. Routh–Hurwitz gives the sufficient condition.", sec=S)
P("The steady state error resulting from the input r(t) = 2 + 3t + 4t^{2} for the unity feedback system with G(s) = 10/[s^{2}(s + 4)] is",
  ["2.4", "4.0", "Zero", "3.2"], 3,
  "Type 2: K_{p} = K_{v} = ∞, K_{a} = lim s^{2}G = 10/4 = 2.5.\n4t^{2} = 8 × (t^{2}/2) → e_{ss} = 0 + 0 + 8/K_{a} = ==3.2==.", fig=(21, 232, 578, 632, 712), sec=S)
P("The characteristic equation of a control system is F(s) = s^{4} + s^{3} + 3s^{2} + 2s + 5 = 0. The system is",
  ["stable", "critically stable", "conditionally stable", "unstable"], 3,
  "Routh first column: 1, 1, (3 − 2) = 1, (2 − 5)/1 = −3, 5 → two sign changes → two RHP roots → ==unstable==.", sec=S)
P("Choose the right matches:\n1. For a stable system, phase margin – positive\n2. For critical stability, gain margin – zero\n3. For an oscillatory system, phase margin – negative\n4. For instability, gain margin – positive",
  ["1 and 2 are correct", "1 and 3 are correct", "2 and 3 are correct", "3 and 4 are correct"], 0,
  "Stable: GM and PM positive. Critically (marginally) stable/oscillatory: GM = 0 dB and PM = 0. Unstable: both negative. So ==1 and 2== are correct.", sec=S)
P("The closed loop transfer function of a system is C(s)/R(s) = K/(s^{2} + As + K). The characteristic equation of the system is",
  ["s^{2} + As + 2K = 0", "s^{2} + As + K = 0", "s^{2} + As + K^{2} = 0", "s^{2} + As = 0"], 1,
  "Characteristic equation = denominator of the closed loop TF = 0 → ==s^{2} + As + K = 0== (ω_{n} = √K, ζ = A/(2√K)).", sec=S)
P("The steady state error is",
  ["e_{ss} = lim_{s→0} sE(s)", "e_{ss} = lim_{s→∞} sE(s)", "e_{ss} = lim_{s→0} E(s)", "e_{ss} = lim_{s→∞} E(s)"], 0,
  "Final value theorem: e_{ss} = lim_{t→∞} e(t) = ==lim_{s→0} sE(s)==, with E(s) = R(s)/(1 + G(s)H(s)). Initial value: lim_{s→∞} sE(s).", sec=S)
P("Construct the Routh array and determine the stability of the system whose characteristic equation is s^{6} + 2s^{5} + 8s^{4} + 12s^{3} + 20s^{2} + 16s + 16 = 0. Also determine the number of roots in the right half, left half and on the imaginary axis.",
  ["Marginally stable", "Unstable", "Stable", "Zero"], 0,
  "s^{6}: 1 8 20 16 | s^{5}: 2 12 16 (÷2: 1 6 8) | s^{4}: 2 12 16 (÷2: 1 6 8) | s^{3}: row of zeros.\nAuxiliary A(s) = s^{4} + 6s^{2} + 8 = 0 → s = ±j√2, ±j2 (4 roots on the jω axis). dA/ds = 4s^{3} + 12s → continue: 1, 3 | 3, 8 | 1/3 | 8 — no sign change.\n0 RHP, 2 LHP, 4 on jω axis → ==marginally stable==.", sec=S)
P("The network shown (R_{1} in the series arm, R_{2} in series with C in the shunt arm) is a",
  ["phase lag network", "phase lead network", "differentiator", "phase lead lag network"], 0,
  "V_{o}/V_{in} = (1 + sR_{2}C)/(1 + s(R_{1} + R_{2})C): the pole is nearer the origin than the zero → ==phase lag network== (improves steady-state accuracy).", fig=(23, 255, 462, 612, 600), sec=S)
P("The characteristic equation of a control system is s^{3} + Ks^{2} + 9s + 18 = 0. When the system is marginally stable, the frequency of sustained oscillations is",
  ["2 rad/s", "1.414 rad/s", "1.732 rad/s", "3 rad/s"], 3,
  "Routh s^{1} row: (9K − 18)/K = 0 → K = 2. Auxiliary: 2s^{2} + 18 = 0 → ω = ==3 rad/s==.", sec=S)
P("The transfer function V_{2}(s)/V_{1}(s) of the circuit shown (series C; shunt R in series with C) is",
  ["(2 + RCs)/RCs", "(1 + RCs)/(2 + RCs)", "(1 + RCs)/RCs", "(2 + RCs)/(1 + RCs)"], 1,
  "V_{2}/V_{1} = (R + 1/sC)/(R + 2/sC) = ==(1 + RCs)/(2 + RCs)==.", fig=(24, 295, 240, 600, 392), sec=S)
P("In a block diagram representation,",
  ["output is the product of input and transfer function, where all of them are in the Laplace domain", "output is the ratio of input and transfer function, where all of them are in the Laplace domain", "output is the product of input and transfer function, where all of them are in the time domain", "output is the ratio of input and transfer function, where all of them are in the time domain"], 0,
  "==C(s) = G(s)R(s)== in the s-domain. In the time domain the output is the convolution c(t) = g(t) * r(t), not a product.", sec=S)
P("In a pneumatic system, ______ is the analogous quantity to electric current in an electrical system.",
  ["air flow rate", "pressure", "temperature", "volume"], 0,
  "Pneumatic ↔ electrical: ==air flow rate ↔ current==, pressure ↔ voltage, pneumatic resistance ↔ R, capacitance (volume) ↔ C.", sec=S)
P("The impulse response of a linear system is e^{−t}, t > 0. The corresponding transfer function is",
  ["1/[s(s + 1)]", "1/(s + 1)", "1/s", "s/(s + 1)"], 1,
  "Transfer function = Laplace transform of the impulse response: L{e^{−t}} = ==1/(s + 1)==.", sec=S)
P("For a second order system, if both roots of the characteristic equation are real (and unequal), the damping ratio will be",
  ["less than unity", "equal to unity", "equal to zero", "greater than unity"], 3,
  "ζ > 1: real, unequal roots (==overdamped==). ζ = 1: real equal roots (critically damped). 0 < ζ < 1: complex roots (underdamped). ζ = 0: imaginary roots (undamped).", sec=S)
P("In the general transfer function of a second-order system, C(s)/R(s) = ω_{n}^{2}/(s^{2} + 2ζω_{n}s + ω_{n}^{2}), the terms ζ and ω_{n} stand respectively for",
  ["error coefficient and undamped natural frequency of oscillations", "damping factor and undamped natural frequency of oscillations", "phase margin and undamped natural frequency of oscillations", "damping factor and angular velocity"], 1,
  "ζ = ==damping ratio (factor)==, ω_{n} = ==undamped natural frequency==. Damped frequency ω_{d} = ω_{n}√(1 − ζ^{2}).", sec=S)
P("The value of the C/R ratio of the signal flow graph shown (forward gains 1, then three parallel branches 2, 4 and 5, then 3 and 1; feedback −3 from after the 3 branch back to the start of the parallel branches) is",
  ["33/83", "33/100", "36/83", "36/100"], 1,
  "Forward paths: 1·2·3·1 = 6, 1·4·3·1 = 12, 1·5·3·1 = 15 → ΣP = 33.\nLoops: 2·3·(−3) = −18, 4·3·(−3) = −36, 5·3·(−3) = −45 (all touching each other).\nΔ = 1 − (−99) = 100; all Δ_{k} = 1 → C/R = ==33/100==.", fig=(26, 290, 215, 585, 358), sec=S)
P("The maximum overshoot formula is",
  ["[C(t_{p}) − C(∞)]/C(∞) × 100", "[C(∞) − C(t_{p})]/C(t_{p}) × 100", "[C(t_{p}) − C(∞)]/C(t_{p}) × 100", "[C(∞) − C(t_{p})]/C(∞) × 100"], 0,
  "%M_{p} = ==[c(t_{p}) − c(∞)]/c(∞) × 100== = e^{−ζπ/√(1−ζ^{2})} × 100; t_{p} = π/ω_{d}.", sec=S)

S = EC
P("When a load is connected to 230∠10° V, it draws a current of 10∠−50° A. What are the real and reactive power of the load?",
  ["1992 W, 1150 VAR", "1150 W, 1150 VAR", "1626 W, 2086 VAR", "1150 W, 1992 VAR"], 3,
  "φ = 10° − (−50°) = 60°, S = 230 × 10 = 2300 VA.\nP = 2300 cos 60° = ==1150 W==, Q = 2300 sin 60° = ==1992 VAR== (lagging).", sec=S)
P("A three phase balanced inductive load draws a current of 10 A and consumes 6 kW when connected to a 400 V supply. What is the power factor of the load?",
  ["0.866 lag", "0.5 lag", "0.866 lead", "0.5 lead"], 0,
  "cos φ = P/(√3V_{L}I_{L}) = 6000/(1.732 × 400 × 10) = ==0.866 lagging== (inductive).", sec=S)
P("The reading of the wattmeter connected to measure the reactive power in a 3φ circuit is zero; the line voltage is 400 V and line current 15 A. The power factor of the circuit is",
  ["zero", "unity", "0.8", "0.5"], 1,
  "Reactive power Q = √3 × (one-wattmeter reactive reading) = 0 → φ = 0 → ==unity pf==.", sec=S)
P("A balanced star-connected load of (4 + j3) Ω per phase is connected to a balanced 3-phase 400 V supply. The phase current is 12 A. The value of real power is",
  ["5650.24 W", "6650.88 W", "7650.78 W", "8750.67 W"], 1,
  "As per the key: cos φ = 4/5 = 0.8, P = √3V_{L}I_{L} cos φ = 1.732 × 400 × 12 × 0.8 = ==6650.88 W==.\nNote: the data do not quite agree — 400 V across 5 Ω per phase would actually give 46.2 A. Using the given 12 A with R: 3I^{2}R = 1728 W. The paper's answer uses the √3 V I cos φ formula.", sec=S)
P("For the network shown, if V_{s} = 1 V and V = 0, then I = −5 A; and if V_{s} = 0 and V = 1 V, then I = 1/2 A. The values of I_{SC} and R_{N} of the Norton equivalent across AB would be respectively",
  ["−5 A and 2 Ω", "10 A and 0.5 Ω", "5 A and 2 Ω", "2.5 Ω and 5 Ω"], 2,
  "V = 0 means AB shorted: current into A = −5 A → short-circuit current out of A, ==I_{SC} = 5 A==.\nV_{s} = 0: I = V/R_{N} → R_{N} = 1/0.5 = ==2 Ω==.", fig=(28, 230, 312, 640, 442), sec=S)
P("The y parameters of the circuit shown (2 Ω series arm, 2 Ω shunt at port 1, 1 Ω shunt at port 2; the paper prints 'φ parameters') are",
  ["1, −1/2, −1/2 and 3/2", "2, −2, −2 and 1", "1, −1, −1 and 3", "2, −1, −1 and 3"], 0,
  "π network: y_{11} = 1/2 + 1/2 = ==1==, y_{12} = y_{21} = −1/2, y_{22} = 1/2 + 1/1 = ==3/2== S. (The 1 V source is killed when finding parameters.)", fig=(28, 270, 612, 600, 778), sec=S)
P("The expression for the current i in the 1 kΩ resistor in the circuit shown (2 μF capacitor charged from 50 V at x, then switched to the 1 kΩ at y) is",
  ["0.05e^{−500t} A", "5e^{−500t} A", "0.5e^{−1000t} A", "50e^{−1000t} A"], 0,
  "Capacitor charged to 50 V, then discharges through 1 kΩ: τ = RC = 2 ms.\ni = (50/1000)e^{−t/τ} = ==0.05e^{−500t} A==.", fig=(29, 250, 247, 600, 425), sec=S)
P("In an a.c. circuit, v = 100 sin(ωt + 30°) V and i = 5 sin(ωt − 30°) A. Find the apparent power and reactive power.",
  ["500 VA, 433 VAr", "354 VA, 306.5 VAr", "250 VA, 217 VAr", "354 VA, 177 VAr"], 2,
  "S = V_{m}I_{m}/2 = 500/2 = ==250 VA==; φ = 60° → Q = 250 sin 60° = ==216.5 VAr== (P = 125 W).", sec=S)
P("The parameters widely used in transmission line theory are",
  ["Z parameters", "Y parameters", "ABCD parameters", "h parameters"], 2,
  "==ABCD (transmission) parameters== relate sending-end V, I to receiving-end V, I (AD − BC = 1). z: two-port impedance; h: transistors.", sec=S)
P("An RL series circuit draws a current of 1 A when connected across a 10 V, 1 rad/s a.c. supply. Assuming the resistance to be 5 Ω, find the inductance of the circuit.",
  ["√75 H", "100 mH", "√10 mH", "0.1 H"], 0,
  "|Z| = 10/1 = 10 Ω → X_{L} = √(100 − 25) = √75 Ω → L = X_{L}/ω = ==√75 H== (≈ 8.66 H).", sec=S)
P("For the circuit shown (10 V source, 90 Ω, 100 μF, 10 Ω and 5 H in series), determine the bandwidth. The resonant frequency of the circuit is 7.12 Hz.",
  ["2.17 Hz", "3.23 Hz", "2.57 Hz", "3.178 Hz"], 3,
  "Series RLC: BW = R/(2πL) = (90 + 10)/(2π × 5) = ==3.18 Hz==. (Q = f_{0}/BW ≈ 2.24.)", fig=(30, 255, 452, 625, 612), sec=S)
P("The peak factor and form factor of a sinusoidal waveform are respectively",
  ["1.11, 1.414", "1.414, 1.11", "1.41, 1.14", "1.14, 1.11"], 1,
  "Sine: peak (crest) factor = V_{m}/V_{rms} = ==1.414==, form factor = V_{rms}/V_{avg} = ==1.11==. Square wave: 1, 1. Triangle: 1.732, 1.155.", sec=S)
P("What is the phase angle between voltage and current of a series RLC circuit at resonance?",
  ["0°", "45°", "60°", "90°"], 0,
  "At resonance X_{L} = X_{C}, Z = R (purely resistive, minimum) → ==φ = 0°==, unity pf, current maximum.", sec=S)
P("If the lower cut-off frequency is 2400 Hz and the upper cut-off frequency is 2800 Hz, then the bandwidth will be",
  ["2400 Hz", "5200 Hz", "400 Hz", "2800 Hz"], 2,
  "BW = f_{2} − f_{1} = 2800 − 2400 = ==400 Hz==. (f_{0} = √(f_{1}f_{2}) ≈ 2592 Hz.)", sec=S)
P("Determine the RMS current in the circuit shown (0.01 μF capacitor across V_{rms} = 5 V, f = 5 kHz).",
  ["1.57 mA", "2.57 mA", "3.57 mA", "0.57 mA"], 0,
  "X_{C} = 1/(2πfC) = 1/(2π × 5000 × 10^{−8}) = 3183 Ω → I = 5/3183 = ==1.57 mA==.", fig=(31, 330, 572, 540, 760), sec=S)
P("Determine the Thevenin voltage V_{TH} across AB for the circuit shown (50 V source through 10 Ω and 25 V source through 5 Ω, both meeting at A; B is the common return).",
  ["33.3 V", "23.3 V", "13.3 V", "3.3 V"], 0,
  "Millman: V_{TH} = (50/10 + 25/5)/(1/10 + 1/5) = 10/0.3 = ==33.3 V==.", fig=(32, 220, 245, 640, 402), sec=S)
P("Find the current i in the circuit shown (5 A source, a 5 Ω + 5 V branch and an 8 V source, all in parallel; i flows up through the 8 V source).",
  ["2.2 A", "4.4 A", "−2.2 A", "−4.4 A"], 3,
  "The 8 V source fixes the top node at 8 V. Middle branch: (8 − 5)/5 = 0.6 A downward.\nKCL at top node: 5 + i = 0.6 → ==i = −4.4 A== (the 8 V source actually absorbs 4.4 A).", fig=(32, 270, 555, 605, 692), sec=S)
P("The resistance of a 5 m length of wire is 600 Ω. Determine the resistance of an 8 m length of the same wire.",
  ["1000 Ω", "980 Ω", "960 Ω", "1200 Ω"], 2,
  "R ∝ l → R = 600 × 8/5 = ==960 Ω==.", sec=S)
P("An inductance of 2 mH takes a current of i = 5.0(1 − e^{−5000t}) A. The stored energy and the voltage across the inductor are",
  ["25 mJ, 25e^{−5000t} V", "50 mJ, 50e^{−5000t} V", "25 mJ, 50e^{−5000t} V", "50 mJ, 25e^{−5000t} V"], 2,
  "Final energy W = ½LI^{2} = ½ × 2 × 10^{−3} × 25 = ==25 mJ==.\nv = L di/dt = 2 × 10^{−3} × 5 × 5000 e^{−5000t} = ==50e^{−5000t} V==.", sec=S)
P("The superposition theorem is valid for ______ response.",
  ["only power", "only current", "only voltage", "voltage and current"], 3,
  "Superposition applies to linear responses — ==voltage and current==; NOT to power (P ∝ I^{2} is nonlinear).", sec=S)

S = EMF
P("Ampere's circuital law in point form is given by",
  ["curl (V) = I", "curl (B) = I", "curl (D) = J", "curl (H) = J"], 3,
  "==∇ × H = J== (static); with displacement current ∇ × H = J + ∂D/∂t. Integral form: ∮H·dl = I_{enc}.", sec=S)
P("A coil of 200 turns is wound on a non-magnetic core having a mean circumference of 100 mm and a cross sectional area of 100 mm^{2}. The inductance of the coil corresponding to a magnetising current of 2 A will be",
  ["5.024 μH", "50.24 μH", "16.42 μH", "1.642 μH"], 1,
  "L = μ_{0}N^{2}A/l = 4π × 10^{−7} × 200^{2} × 10^{−4}/0.1 = ==50.27 μH== (independent of current for an air core).", sec=S)
P("Biot-Savart's law states the relation between magnetic field intensity and",
  ["electric intensity", "electric current", "work done", "vector potential"], 1,
  "dH = I dl × a_{R}/(4πR^{2}) — field due to a ==current element==.", sec=S)
P("C = 40 nF, d = 0.1 mm and A = 0.15 m^{2}. Determine the relative permittivity of the dielectric material used in the parallel plate capacitor.",
  ["2.56", "2.82", "3.01", "3.46"], 2,
  "ε_{r} = Cd/(ε_{0}A) = (40 × 10^{−9} × 10^{−4})/(8.854 × 10^{−12} × 0.15) = ==3.01==.", sec=S)
P("The laws of electromagnetic induction (Faraday's and Lenz's laws) are summarised in the equation",
  ["e = L di/dt", "e = −dψ/dt", "e = iR", "R = e/i"], 1,
  "==e = −dψ/dt== (ψ = Nφ flux linkage): magnitude by Faraday, the minus sign is Lenz (opposes the change).", sec=S)
P("A conductor of length L carrying current I is placed parallel to a strong magnetic field. The force experienced by the conductor will be",
  ["BL^{2}I", "BIL", "BI^{2}L", "zero"], 3,
  "F = BIL sin θ; parallel → θ = 0 → ==F = 0==. Maximum (BIL) when perpendicular.", sec=S)
P("In a lossless medium, the intrinsic impedance η = 60π and μ_{r} = 1. The value of the dielectric constant ε_{r} is",
  ["2", "1", "4", "8"], 2,
  "η = 120π√(μ_{r}/ε_{r}) = 60π → √ε_{r} = 2 → ==ε_{r} = 4==.", sec=S)
P("The value of the standing wave ratio (SWR) in free space for a reflection coefficient Γ = −1/3 (the paper says 'transmission coefficient') is",
  ["2/3", "0.5", "4.0", "2.0"], 3,
  "SWR = (1 + |Γ|)/(1 − |Γ|) = (4/3)/(2/3) = ==2==. Range 1 (matched) to ∞ (open/short).", sec=S)
P("The plane y = 0 carries a uniform current of 30a_{z} mA/m. At (1, 10, −2), the magnetic field intensity is",
  ["−15a_{x} mA/m", "15a_{x} mA/m", "477.5a_{y} A/m", "18.95a_{y} nA/m"], 0,
  "Infinite current sheet: H = ½K × a_{n}; at y = 10, a_{n} = a_{y}.\nH = ½ × 30 (a_{z} × a_{y}) = ==−15a_{x} mA/m== (independent of distance).", sec=S)
P("A point charge of 2 nC is located at the origin. Find the value of potential at P(1, 0, 0) m.",
  ["6.42 V", "27.01 V", "17.98 V", "36.12 V"], 2,
  "V = Q/(4πε_{0}r) = 8.99 × 10^{9} × 2 × 10^{−9}/1 = ==17.98 V==.", sec=S)
P("Point charges Q_{1} = 2 nC and Q_{2} = 3 nC are at a distance apart. Choose the incorrect statement.",
  ["A point charge Q_{3} = −5 nC located at the midpoint between Q_{1} and Q_{2} experiences no net force", "The force on Q_{1} is repulsive", "As the distance between them decreases, the force on Q_{1} increases linearly", "The force on Q_{2} is the same in magnitude as that on Q_{1}"], 2,
  "Coulomb force ∝ 1/r^{2} — it rises as the ==inverse square, not linearly==, so (C) is incorrect (key).\nNote: (A) is also wrong — at the midpoint Q_{3} feels 2 : 3 unequal pulls, so the net force is not zero. Choose C as per the key.", sec=S)
P("For a (good) conductor, the field strength at a distance equal to the skin depth is X % of the field strength at its surface. The value of X is",
  ["zero", "50 %", "36 %", "26 %"], 2,
  "E = E_{0}e^{−z/δ}; at z = δ: e^{−1} = ==36.8 %== (≈ 37 %). δ = 1/√(πfμσ). (For a perfect conductor δ = 0.)", sec=S)
P("The work done by the force F = 4a_{x} − 3a_{y} + 2a_{z} (on a 1 nC charge) giving it a displacement of 10a_{x} + 2a_{y} − 7a_{z} m is",
  ["103 nJ", "60 nJ", "64 nJ", "20 nJ"], 3,
  "F·d = 40 − 6 − 14 = 20. Treating the given vector as the field acting on the 1 nC charge: W = Q(E·d) = ==20 nJ== (key).", sec=S)
P("The electric flux density is defined as",
  ["permittivity multiplied by electric field intensity", "permittivity multiplied by number of magnetic flux lines", "permeability multiplied by electric field intensity", "permeability multiplied by number of flux lines"], 0,
  "==D = εE== (C/m^{2}). Magnetic counterpart: B = μH.", sec=S)
# Q115 skipped: same question as 2019 Q16.
P("Usually a collection of positive charge is considered when constructing a Gaussian surface. If a Gaussian surface encloses a collection of negative charges, then for such a surface",
  ["the normal component of D will become zero", "the normal component of D will point inwards", "the normal component of D will point outwards", "the normal component of D will point to infinity"], 1,
  "∮D·dS = Q_{enc} < 0 → the flux is negative → D_{n} ==points inwards== (lines end on negative charge).", sec=S)
P("Find the total charge enclosed by a cube of 2 m side, centred at the origin with edges parallel to the axes, when D over the cube is 5x^{3}a_{x} C/m^{2}.",
  ["10 C", "20 C", "30 C", "40 C"], 3,
  "ρ_{v} = ∇·D = 15x^{2}. Q = ∫∫∫15x^{2} dx dy dz over −1…1 = 15 × (2/3) × 2 × 2 = ==40 C==.\n• Check by flux: x = ±1 faces: 5 × 4 + 5 × 4 = 40 C.", sec=S)
P("Determine the divergence of the vector x^{2}yz a_{x} + xz a_{z}.",
  ["0", "1", "2xyz + x", "2xyz + y"], 2,
  "∂(x^{2}yz)/∂x + ∂(xz)/∂z = ==2xyz + x==.", sec=S)
P("In a non-magnetic medium the peak value of the electric field is 12 V/m. If the relative permittivity is ε_{r} = 100/π^{2}, the time average power per m^{2} will be",
  ["6π^{2} W", "0.6/π W", "6/π^{2} W", "12/π^{2} W"], 2,
  "η = 120π/√ε_{r} = 120π × π/10 = 12π^{2} Ω.\nP_{avg} = E_{0}^{2}/(2η) = 144/(24π^{2}) = ==6/π^{2} W/m^{2}==.", sec=S)
P("Gauss's law relates the electric field intensity E with the volume charge density ρ at a point as",
  ["∇ × E = ε_{0}ρ", "∇·E = ρ/ε_{0}", "∇ × E = ρ/ε_{0}", "∇·E = ε_{0}ρ"], 1,
  "Point form: ∇·D = ρ_{v} → ==∇·E = ρ/ε_{0}== (free space).", sec=S)

S = MI
P("The resolution of an 8 bit DAC will be",
  ["1/288", "1/128", "1/255", "1/64"], 2,
  "Resolution = 1/(2^{n} − 1) = ==1/255== of full scale (≈ 0.39 %). Some books use 1/2^{n} = 1/256.", sec=S)
P("A 10-bit digital ramp ADC is using a 300 kHz clock. The maximum conversion time is",
  ["3576 μs", "3776 μs", "3476 μs", "3376 μs"], 3,
  "Max time = (2^{n} − 1) clock periods = 1023/300 kHz = 3410 μs (2^{n}: 3413 μs).\nThe nearest option (and the key) is ==3376 μs==; the printed figures are slightly off.", sec=S)
P("What waveform is applied to the horizontal plates in order to display a sine wave in a CRO?",
  ["sinusoidal", "square", "sawtooth", "triangular"], 2,
  "The time base applies a ==sawtooth (ramp)== to the X plates so the spot sweeps linearly with time; the signal goes to the Y plates.", sec=S)
P("X–Y recorders",
  ["record one quantity with respect to another quantity", "record one quantity on X-axis with respect to time on Y-axis", "record one quantity on Y-axis with respect to time on X-axis", "record one quantity on X-axis with respect to time on Z-axis"], 0,
  "An X–Y recorder plots ==one variable against another== (e.g. B–H curve). Strip-chart recorders plot a variable against time.", sec=S)
P("The following statements are about the thermocouple transducer:\nI. A thermocouple is an active transducer\nII. The electrical energy is generated by the temperature gradient\nChoose the correct answer.",
  ["Statements I and II are true", "Statements I and II are false", "Statement I is true but II is false", "Statement I is false but II is true"], 0,
  "Thermocouple: ==active (self-generating)==, Seebeck emf from the temperature difference between junctions. Both true.", sec=S)
P("A quartz crystal has a thickness of 2 mm and a voltage sensitivity of 0.1 Vm/N. It is subjected to a pressure of 20 kN/m^{2}. The voltage developed will be",
  ["1 V", "2 V", "4 V", "8 V"], 2,
  "E_{0} = g t p = 0.1 × 2 × 10^{−3} × 20 × 10^{3} = ==4 V==.", sec=S)
P("In a direct magnetic tape recording system, the reproducing head and amplifier characteristics are",
  ["−6 dB/octave, +6 dB/octave", "−6 dB/octave, +20 dB/decade", "+6 dB/octave, −6 dB/octave", "−20 dB/decade, +20 dB/decade"], 2,
  "Reproduce head output ∝ dφ/dt ∝ f → ==+6 dB/octave==; the equalising amplifier has ==−6 dB/octave== to give a flat overall response.", sec=S)
P("The Kelvin double bridge is best suited for the measurement of",
  ["low capacitance value", "high value of capacitance", "low value of resistance", "high value of resistance"], 2,
  "Kelvin double bridge: ==low resistance (< 1 Ω)== — the second ratio arms cancel lead and contact resistance. Wheatstone: medium R; megger / loss of charge: high R.", sec=S)
P("The following factors decide the accuracy in a bridge measurement:\n(1) Accuracy of the null indicator\n(2) Accuracy of the bridge components\n(3) Sensitivity of the null indicator\n(4) Applied voltage to the bridge system\nSelect the correct answer.",
  ["(1) and (2)", "(2) and (3)", "(3) and (4)", "(1) and (3)"], 1,
  "Bridge accuracy depends on the ==accuracy of the known arms== and the ==sensitivity of the null detector== — the detector only has to show zero, so its own calibration accuracy does not matter.\nNote: the copy's tick is on (1) and (2); the standard textbook statement gives (2) and (3).", sec=S)
P("The disadvantage of Maxwell's bridge is that",
  ["both inductance and Q of a coil cannot be measured", "measurement is not independent of frequency", "inductance cannot be measured over a wide range of Q", "the number of components is large"], 2,
  "Maxwell (inductance–capacitance) bridge suits ==medium Q (1 < Q < 10)== only: high-Q coils need impractically large R, very low Q gives balance convergence trouble. Hay's bridge: high Q (> 10).", sec=S)
P("In an Anderson bridge, the unknown inductance is measured in terms of known",
  ["resistance", "capacitance", "inductance and resistance", "resistance and capacitance"], 3,
  "Anderson bridge (modified Maxwell): L from a standard ==capacitor and resistors==; good for a wide range of inductance, even low Q.", sec=S)
P("An LVDT has",
  ["one primary coil and one secondary coil", "one primary coil and two secondary coils", "two primary coils and one secondary coil", "two primary coils and two secondary coils"], 1,
  "LVDT: ==one primary, two identical secondaries in series opposition==; output ∝ core displacement, phase gives direction.", sec=S)
# Q133 skipped: same question as 2022 Q82.
P("Which one of the following passive components has the most precise and accurate standard?",
  ["resistance", "inductance", "capacitance", "conductance"], 0,
  "==Resistance== standards (manganin, quantum Hall) are the most precise and stable.", sec=S)
P("A 100 V voltmeter has a full scale accuracy of 5 %. When reading 50 V, the error will be",
  ["10 %", "5 %", "2.5 %", "1.25 %"], 0,
  "Limiting error = 5 % × 100 = ±5 V → at 50 V: 5/50 = ==10 %==. Always read near full scale.", sec=S)
P("The primary winding of a 1000/5 A, 50 Hz current transformer has a single turn. Its secondary burden consists of a non-inductive impedance of 1.4 Ω. The ratio error is",
  ["−3.85 %", "−4 %", "+3.85 %", "+4 %"], 0,
  "Turns ratio n = 200 (1 primary turn, 200 secondary turns). With a resistive burden, the core-loss (in-phase) component of exciting current adds directly: in the textbook version of this problem it makes the actual ratio R = 200 + 8 = 208.\nRatio error = (K_{n} − R)/R = (200 − 208)/208 = ==−3.85 %== (as per the key; the paper leaves out the core data).\n• CT ratio error is negative when the actual ratio is more than nominal.", sec=S)
P("A wattmeter has a full scale range of 2500 W. It has an error of ±1 % of the true value. The range of reading if the true power is 1250 W is",
  ["1225 W – 1275 W", "1245 W – 1255 W", "1200 W – 1300 W", "1237.5 W – 1262.5 W"], 3,
  "±1 % of the TRUE value: 1250 ± 12.5 = ==1237.5 – 1262.5 W==. (If ±1 % of full scale: ±25 W → 1225–1275 W.)", sec=S)
P("In an electrodynamometer type wattmeter,",
  ["the current coil is made fixed", "the pressure coil is fixed", "any one of the two coils can be made fixed", "both the coils should be movable"], 0,
  "The heavy, high-current ==current coil is fixed==; the light pressure (voltage) coil is the moving coil.", sec=S)
P("A 5 A ammeter has a resistance of 0.01 Ω. Determine the efficiency of the instrument.",
  ["0.05 A per watt", "20 A per watt", "0.002 A per watt", "500 A per watt"], 1,
  "Ammeter 'efficiency' = full-scale current/power consumed. P = I^{2}R = 25 × 0.01 = 0.25 W → 5/0.25 = ==20 A/W==. (Voltmeter: ohms per volt.)", sec=S)
P("The operating coil of a 250 V moving iron voltmeter has a resistance of 500 Ω and an inductance of 1 H. The series resistance is 2000 Ω. The instrument reads correctly when a direct voltage of 250 V is applied. What will it read when 250 V at 50 Hz is applied?",
  ["300 V", "248 V", "358 V", "200 V"], 1,
  "R = 2500 Ω, X_{L} = 314.2 Ω → Z = 2519.7 Ω.\nReading = 250 × R/Z = 250 × 2500/2519.7 = ==248 V== (MI voltmeters read low on ac; a capacitor across the series R compensates).", sec=S)

S = EM
P("A stepper motor with a step angle of 15° has a stepping frequency of 300 steps/second. The stepper motor speed will be",
  ["300 rpm", "750 rpm", "720 rpm", "350 rpm"], 1,
  "N = βf × 60/360 = 15 × 300/6 = ==750 rpm==.", sec=S)
P("The amount of torque required to move a stepper motor one full step (with the windings energised) is called",
  ["holding torque", "residual torque", "detent torque", "developed torque"], 0,
  "==Holding torque==: the maximum torque the energised, standing motor can resist before it slips a step. Detent (residual) torque: with windings NOT energised (PM motors only).", sec=S)
P("A 3φ, 11 kV, 50 Hz, 10 MVA star connected synchronous generator has an armature reactance of 2.2 Ω/phase. The leakage reactance is 0.15 times the armature reactance. The armature resistance is negligible. The synchronous reactance per phase is",
  ["2.35 Ω", "2.05 Ω", "2.53 Ω", "0.33 Ω"], 2,
  "X_{s} = X_{ar} + X_{l} = 2.2 + 0.15 × 2.2 = 2.2 + 0.33 = ==2.53 Ω==.", sec=S)
P("In the 'V' curve shown for a synchronous motor, the parameters on the y and x co-ordinates are respectively",
  ["armature current and field current", "power factor and field current", "armature current and torque", "torque and field current"], 0,
  "V curve: ==armature current (y) vs field current (x)== at constant load; the minimum is at unity pf. pf vs I_{f} gives an inverted V.", fig=(45, 345, 248, 520, 365), sec=S)
P("The damper winding in a synchronous motor",
  ["reduces winding losses", "serves to start the motor", "improves the p.f of the motor", "increases hunting of the motor"], 1,
  "Damper (amortisseur) bars ==start the motor as an induction motor== and also SUPPRESS hunting.", sec=S)
P("A 4 pole 50 Hz synchronous machine runs at",
  ["750 rpm", "1500 rpm", "3000 rpm", "1440 rpm"], 1,
  "N_{s} = 120f/P = 6000/4 = ==1500 rpm== (a synchronous machine has zero slip; 1440 rpm would be an induction motor).", sec=S)
P("The rotor of a hysteresis synchronous motor",
  ["has salient poles", "has low permeability", "slips behind the stator flux", "is made of high-retentivity hard steel"], 3,
  "Hysteresis motor rotor: smooth cylinder of ==hard magnetic steel with high retentivity== (large hysteresis loop); quiet, used in clocks and record players.", sec=S)
P("A 25 kVA, Y–Δ connected, 3 phase transformer has a voltage rating of 3.3 kV on the primary side. If the turns ratio is 5 : 1, the line current on the secondary side is",
  ["37.88 A", "65.6 A", "50 A", "13.12 A"], 0,
  "Primary phase V = 3300/√3 = 1905 V → secondary phase (= line, delta) = 1905/5 = 381 V.\nI_{L2} = 25000/(√3 × 381) = ==37.88 A==.", sec=S)
P("The supply voltage to an induction motor is reduced by 10 %. By what percentage, approximately, will the maximum torque decrease?",
  ["5 %", "10 %", "20 %", "40 %"], 2,
  "T_{max} ∝ V^{2} → 0.9^{2} = 0.81 → decrease ≈ 19 % ≈ ==20 %==. (Slip at T_{max} is unchanged.)", sec=S)
P("Match List I (machine) with List II (graph):\n(a) DC motor  (b) DC generator  (c) Alternator  (d) Induction motor\n1. Circle diagram  2. V-curve  3. Open circuit characteristics  4. Speed-torque characteristics",
  ["a-4, b-3, c-1, d-2", "a-3, b-4, c-2, d-1", "a-4, b-3, c-2, d-1", "a-3, b-4, c-1, d-2"], 2,
  "DC motor – speed-torque; DC generator – OCC; synchronous machine – V-curve; induction motor – circle diagram → ==4, 3, 2, 1==.", sec=S)
P("A 2000/200 V, 20 kVA ideal transformer has 66 turns in the secondary. The number of primary turns is",
  ["440", "660", "550", "330"], 1,
  "N_{1} = N_{2} × V_{1}/V_{2} = 66 × 10 = ==660==.", sec=S)
P("The maximum efficiency of a 100 kVA transformer having an iron loss of 900 W and full load copper loss of 1600 W occurs at",
  ["60 kVA", "75 kVA", "80 kVA", "90 kVA"], 1,
  "x = √(P_{i}/P_{cu,fl}) = √(900/1600) = 0.75 → ==75 kVA== (where copper loss = iron loss).", sec=S)
P("In practice, plugging or reverse current braking is used in",
  ["controlling elevators, rolling mills, printing presses and machine tools", "where quick motor reversal is desired", "where the load has overhauling characteristics", "for sudden stopping of the motor"], 0,
  "As per the key: plugging is used in ==elevators, rolling mills, printing presses and machine tools==, where the drive must be stopped and reversed quickly. (Regenerative braking suits overhauling loads.)", sec=S)
P("The armature torque of a DC motor is a function of its",
  ["pole flux and speed", "armature current and pole flux", "speed and armature current", "speed alone"], 1,
  "T_{a} = (PZ/2πA)φI_{a} = ==Kφ I_{a}==. Series motor: T ∝ I_{a}^{2} (unsaturated); shunt: T ∝ I_{a}.", sec=S)
P("In a DC machine, the current in each armature coil of a lap connected armature is equal to",
  ["1.5 times the terminal armature current", "0.5 times the terminal armature current", "terminal armature current divided by number of poles", "number of poles divided by the terminal armature current"], 2,
  "Simplex lap: A = P parallel paths → coil current = ==I_{a}/P==. Wave: A = 2 → I_{a}/2.", sec=S)
P("The exciting coils of the commutating poles (interpoles) are connected",
  ["in series with the armature", "in parallel with the armature", "in series with the field coil", "in parallel with the field coil"], 0,
  "Interpole flux must be proportional to armature current to cancel the reactance voltage at every load → coils ==in series with the armature==. Compensating winding too.", sec=S)
P("The speed of a DC motor is",
  ["directly proportional to flux per pole", "inversely proportional to flux per pole", "inversely proportional to applied voltage", "inversely proportional to armature current"], 1,
  "N ∝ E_{b}/φ = (V − I_{a}R_{a})/φ → ==N ∝ 1/φ== (field weakening raises speed).", sec=S)
P("If the load current and flux of a dc motor are held constant and the voltage applied across its armature is increased by 10 %, its speed will",
  ["decrease by about 10 %", "remain unchanged", "increase by about 10 %", "increase by about 20 %"], 2,
  "N ∝ (V − I_{a}R_{a})/φ; with I_{a}R_{a} small, N rises ==by about 10 %== (slightly more, strictly).", sec=S)
P("A 250 V, 4 pole, wave wound DC series motor has 782 conductors on its armature. It has armature and series field resistance of 0.75 Ω. The motor takes a current of 40 A. Estimate its gross torque developed if it has a flux per pole of 25 mWb.",
  ["250 N-m", "251 N-m", "248 N-m", "249 N-m"], 3,
  "Wave: A = 2. T = PZφI_{a}/(2πA) = 4 × 782 × 0.025 × 40/(4π) = ==248.9 N-m==.\n• Speed: E = 250 − 40 × 0.75 = 220 V; N = 60AE/(PφZ) = 26400/78.2 = 337.6 rpm.", sec=S)
P("The induced emf in a dc machine running at 500 rpm is 180 V. What is the value of the induced emf when the machine is running at 600 rpm, assuming the flux to be constant?",
  ["230 V", "216 V", "242 V", "208 V"], 1,
  "E ∝ N (φ constant): E = 180 × 600/500 = ==216 V==.", sec=S)

S = AD
P("The characteristic equation of the SR flip-flop is",
  ["S + RQ_{n}", "S + R̄Q_{n}", "S̄ + Q_{n}", "S̄ + R̄Q_{n}"], 1,
  "==Q_{n+1} = S + R̄Q_{n}== with the constraint SR = 0.\n• JK: JQ̄ + K̄Q; D: D; T: T ⊕ Q.", sec=S)
P("The characteristic equation of the T flip-flop is",
  ["TQ̄_{n} + T", "Q_{n}T", "TQ̄_{n} + T̄Q_{n}", "T̄Q_{n}"], 2,
  "==Q_{n+1} = TQ̄ + T̄Q = T ⊕ Q== (T = 1 toggles).", sec=S)
P("Simplify (A·B + C·D)·[(Ā + B̄)(C̄ + D̄)].",
  ["AB", "A + B", "0", "(A + B)̄"], 2,
  "(Ā + B̄)(C̄ + D̄) = (AB)̄·(CD)̄ = (AB + CD)̄. So the expression is X·X̄ = ==0==.", sec=S)
P("A logic circuit has three inputs A, B and C whose output will be high only when a majority of the inputs are high. The simplified output expression will be",
  ["BC + AC + AB", "B̄C̄ + AC + ĀB", "BC̄ + AC̄ + AB", "AB + B̄C̄ + BC"], 0,
  "Majority function = ==AB + BC + CA== (also the full-adder carry).", sec=S)
P("The primary difference between a counter and a register is",
  ["a register counts data", "a counter can store n bit data but a register can store one bit", "a register has no specific sequence of data", "a counter has no specific sequence of data"], 2,
  "A counter steps through a ==fixed (prescribed) sequence== of states; a register just stores/shifts whatever data is loaded — no specific sequence.", sec=S)
P("A ripple counter with n flip-flops can function as a",
  ["n : 1 counter", "n/2 : 2 counter", "2n : 1 counter", "2^{n} : 1 counter"], 3,
  "n flip-flops → 2^{n} states → ==mod-2^{n} (2^{n} : 1)== divider. Ring counter: n; Johnson: 2n.", sec=S)
P("The logic family which has minimum power dissipation is",
  ["TTL", "I^{2}L", "ECL", "CMOS"], 3,
  "==CMOS== (static power ≈ nW; dissipation mainly dynamic, ∝ CV^{2}f). ECL: fastest, highest power. TTL: ~10 mW/gate.", sec=S)
P("The CMOS NAND gate is constructed using",
  ["NMOS transistors for pull up and PMOS transistors for pull down", "PMOS transistors for pull up and NMOS transistors for pull down", "PMOS transistors for both pull up and pull down", "NMOS transistors for both pull up and pull down"], 1,
  "CMOS NAND: ==2 PMOS in parallel (pull-up), 2 NMOS in series (pull-down)==. NOR: PMOS series, NMOS parallel.", sec=S)
P("The digital circuit shown (two inverters connected in a closed loop) will act as",
  ["an oscillator", "a bistable multivibrator", "a monostable multivibrator", "an astable multivibrator"], 1,
  "Even number (2) of inverters in a loop → positive feedback with two stable states → ==bistable (latch)==. An ODD number (3, 5…) forms a ring oscillator.", fig=(52, 325, 628, 545, 718), sec=S)
P("Universal gates are",
  ["NOR gate", "AND gate", "NAND gate", "NOR gate and NAND gate"], 3,
  "==NAND and NOR== — any Boolean function can be built using only one of them.", sec=S)
P("An op-amp has a differential gain of 10^{3} and a CMRR of 100. The output voltage of the op-amp with inputs of 120 μV and 80 μV will be",
  ["26 mV", "41 mV", "100 mV", "200 mV"], 1,
  "V_{d} = 40 μV, V_{c} = 100 μV; A_{c} = A_{d}/CMRR = 10.\nV_{o} = 10^{3} × 40 μ + 10 × 100 μ = 40 + 1 = ==41 mV==.", sec=S)
P("An amplifier with open loop gain of 10^{4} and feedback factor β = 0.1 has a lower 3 dB frequency of 100 Hz and upper 3 dB frequency of 1 kHz. Find the lower 3 dB frequency in the presence of feedback.",
  ["0.1 Hz", "100 Hz", "10000 Hz", "1000 Hz"], 0,
  "1 + Aβ = 1 + 1000 = 1001 → f_{L}' = f_{L}/(1 + Aβ) = 100/1001 ≈ ==0.1 Hz==; f_{H}' = 1 kHz × 1001 ≈ 1 MHz.", sec=S)
P("In which amplifier is the operating point at an extreme end of its characteristic, so that the quiescent power is very small?",
  ["Class A", "Class B", "Class AB", "Class C"], 1,
  "==Class B==: biased at cut-off, conducts 180°, zero quiescent current, η_{max} = 78.5 %. Class C (< 180°) is biased beyond cut-off.", sec=S)
P("Which of the following is correct? Negative feedback amplifiers increase\n(i) bandwidth  (ii) distortion  (iii) gain  (iv) noise",
  ["(i) and (iv) only", "(ii) only", "(ii) and (iii) only", "(i) only"], 3,
  "Negative feedback ==increases bandwidth== only; it reduces gain, distortion and noise (and stabilises gain).", sec=S)
P("Feedback in an amplifier always helps in",
  ["controlling its output", "increasing its gain", "reducing its input impedance", "stabilizing its gain"], 0,
  "As per the key: feedback (of either kind) is used to ==control the output==. Only NEGATIVE feedback stabilises gain; positive feedback raises it.", sec=S)
P("A single phase full-wave rectifier using semiconductor diodes has a transformer voltage of 35 V rms to centre tap. The load consists of a 40 μF capacitor in parallel with a 250 Ω resistor. Diode and transformer resistance and leakage reactance may be neglected. The power line frequency is 50 Hz. Calculate the dc current I_{dc}.",
  ["132 mA", "100 mA", "90 mA", "250 mA"], 0,
  "V_{m} = 35√2 = 49.5 V. Full wave C filter: V_{dc} = V_{m}/[1 + 1/(4fRC)] = 49.5/[1 + 1/(4 × 50 × 250 × 40 μ)] = 49.5/1.5 = 33 V.\nI_{dc} = 33/250 = ==132 mA==.", sec=S)
P("In a zener regulator circuit, the ripple voltage V_{r}(t) has an rms value of 2 V. Find the rms value of the output ripple for R_{S} = 300 Ω, zener resistance r = 10 Ω and R_{L} = 3 kΩ. Assume V_{dc} is such that the diode is biased in the breakdown region.",
  ["54.5 mV", "34.5 mV", "64.5 mV", "74.5 mV"], 2,
  "Ripple divides between R_{S} and (r ∥ R_{L}) = 9.97 Ω.\nV_{r,out} = 2 × 9.97/(300 + 9.97) = ==64.3 mV ≈ 64.5 mV==.", sec=S)
P("Calculate I_{C} and I_{E} for a transistor that has α_{dc} = 0.98 and I_{B} = 100 μA. Determine the value of β_{dc} (h_{FE}) for the transistor.",
  ["36", "49", "56", "72"], 1,
  "β = α/(1 − α) = 0.98/0.02 = ==49==. I_{C} = βI_{B} = 4.9 mA, I_{E} = 5 mA.", sec=S)
P("For which of the following rectifiers is the peak inverse voltage 2V_{m}, where V_{m} is the maximum value of the input voltage?",
  ["centre-tapped full wave rectifier", "bridge rectifier", "half wave rectifier", "half wave precision rectifier"], 0,
  "==Centre-tapped FWR==: PIV = 2V_{m} (V_{m} per half secondary). Bridge: V_{m}; half wave (resistive): V_{m}; HW with C filter: 2V_{m}.", sec=S)
P("Improper biasing of a transistor circuit leads to",
  ["excessive heat production in the collector", "distortion in the output signal", "faulty location of the load line", "heavy loading of the emitter terminal"], 1,
  "If the Q point is not near the middle of the load line, the signal is clipped (cut-off or saturation) → ==distortion==. Proper biasing gives faithful amplification.", sec=S)

S = DP
P("Which layer is not present in the three-layer structure of IoT?",
  ["application layer", "perception layer", "business layer", "network layer"], 2,
  "Three-layer IoT: perception (sensors) – network – application. The ==business layer== appears only in the five-layer model.", sec=S)
P("In a PCM system, if the code word length is increased from 5 bits to 7 bits, the signal-to-quantization noise ratio improves by a factor of",
  ["7/5", "(7/5)^{2}", "4", "16"], 3,
  "SQNR ∝ 2^{2n} (+6 dB per bit). Two extra bits → 2^{4} = ==16== (12 dB).", sec=S)
P("The topology in which there are n devices and each device has n − 1 ports is",
  ["star topology", "bus topology", "ring topology", "mesh topology"], 3,
  "Full ==mesh==: each device links to every other → n − 1 ports each, n(n − 1)/2 links.", sec=S)
P("The serial data rate is known as the baud rate, i.e.",
  ["number of bits of data transferred per second", "number of bits of data transferred per minute", "number of bits of data transferred per hour", "none of the above"], 0,
  "As per the key, ==bits per second==. Strictly, baud = symbols per second; it equals bit rate only for binary (1 bit per symbol) signalling.", sec=S)
P("PCM for speech coding works at the standard rate of",
  ["32 kb/s", "64 kb/s", "16 kb/s", "8 kb/s"], 1,
  "Telephone PCM: 8 kHz sampling × 8 bits = ==64 kb/s== (DS0). ADPCM: 32 kb/s.", sec=S)
P("Parseval's theorem for the DFT: Σ_{n=0}^{N−1} |x(n)|^{2} =",
  ["(1/N) Σ_{k=0}^{N−1} |X(k)|^{2}", "Σ_{k=0}^{N−1} |X(k)|^{2}", "(1/N) Σ_{k=0}^{N−1} |X(k)|", "Σ_{k=0}^{N−1} |X(k)/2|"], 0,
  "Energy is the same in both domains: ==Σ|x(n)|^{2} = (1/N)Σ|X(k)|^{2}==.", sec=S)
P("A microcontroller normally has which of the following devices on-chip?",
  ["RAM", "ROM", "I/O", "All the above"], 3,
  "A microcontroller = CPU + ==RAM + ROM + I/O ports + timers + serial port== on one chip (e.g. 8051: 128 B RAM, 4 KB ROM, 4 ports, 2 timers).", sec=S)
P("(0.8)^{n} u(n) is a",
  ["power signal", "energy signal", "either energy or power signal", "neither energy nor power signal"], 1,
  "E = Σ 0.64^{n} = 1/(1 − 0.64) = 2.78 (finite) → ==energy signal== (power = 0).", sec=S)
P("Find the convolution of x(n) = {1 at n = −2, 2 at n = −1, 1 at n = 0, 1 at n = 1; 0 elsewhere} with h(n) = δ(n) − δ(n − 1) + δ(n − 2) − δ(n − 3). (↑ marks n = 0.)",
  ["y(n) = {1, 1, 0↑, 1, −2, 0, −1}", "y(n) = {1, 0, 1, −2↑, 0, −1, 1}", "y(n) = {1, 1↑, 0, 1, −2, 0, −1}", "y(n) = {1, 0, 1↑, −2, 0, −1, 1}"], 0,
  "x = [1, 2, 1, 1] from n = −2; h = [1, −1, 1, −1] from n = 0 → y starts at n = −2, length 4 + 4 − 1 = 7.\ny = 1, (−1 + 2) = 1, (1 − 2 + 1) = 0, (−1 + 2 − 1 + 1) = 1, (−2 + 1 − 1) = −2, (−1 + 1) = 0, −1.\n→ ==y(n) = {1, 1, 0↑, 1, −2, 0, −1}== (third term is n = 0).", fig=(58, 120, 410, 735, 885), sec=S)
P("The 8279 is a",
  ["DMA controller", "programmable keyboard display interface", "counter", "interrupt controller"], 1,
  "8279: ==keyboard/display controller==. 8257/8237: DMA; 8253/8254: timer; 8259: interrupt controller; 8255: PPI; 8251: USART.", sec=S)
P("The bit set/reset mode in the 8255 programmable peripheral interface is used to set or reset the pins of",
  ["port A", "port B", "port C", "port A and port B"], 2,
  "BSR mode (control word D7 = 0) sets/resets individual bits of ==port C== only.", sec=S)
P("In the 8255, the control register is addressed by the pins A1 and A0 as",
  ["00", "01", "10", "11"], 3,
  "A1A0: 00 port A, 01 port B, 10 port C, ==11 control register==.", sec=S)
P("The simple input and output mode in the 8255 is",
  ["mode 0", "mode 1", "mode 2", "mode 3"], 0,
  "==Mode 0==: simple I/O. Mode 1: strobed (handshake) I/O. Mode 2: bidirectional (port A only). There is no mode 3.", sec=S)
P("Find the control word of the 8255 PPI for the following configuration: all ports A, B and C are output ports, port A mode bits 00, port B mode bit 0 (simple I/O mode).",
  ["81H", "80H", "25H", "32H"], 1,
  "D7 = 1 (I/O mode), D6D5 = 00, D4 (A) = 0 out, D3 (C upper) = 0, D2 = 0, D1 (B) = 0, D0 (C lower) = 0 → 1000 0000 = ==80H==.", sec=S)
P("If a microprocessor is capable of addressing 64K bytes of memory, its address bus width is",
  ["16 bits", "20 bits", "8 bits", "12 bits"], 0,
  "2^{16} = 65536 = 64K → ==16 address lines== (8085). 8086: 20 lines → 1 MB.", sec=S)
P("Which one of the following is not a vectored interrupt?",
  ["TRAP", "INTR", "RST 3", "RST 7.5"], 1,
  "==INTR== is non-vectored: the device must supply the RST/CALL instruction. TRAP (24H), RST 7.5 (3CH), 6.5 (34H), 5.5 (2CH) are vectored.", sec=S)
P("Find the value of register A (8051) after execution of the following instructions:\nCLR C\nMOV A, #26H\nRRC A\nRRC A\nRRC A",
  ["84H", "09H", "86H", "13H"], 0,
  "RRC rotates right THROUGH carry. A = 0010 0110, CY = 0.\n1st: 0001 0011 (13H), CY = 0 → 2nd: 0000 1001 (09H), CY = 1 → 3rd: 1000 0100 = ==84H==, CY = 1.", sec=S)
P("The status flag that exists in the 8085 microprocessor but not in the 8051 microcontroller is",
  ["carry flag", "auxiliary flag", "zero flag", "overflow flag"], 2,
  "8051 PSW: CY, AC, F0, RS1, RS0, OV, P — ==no zero flag== (JZ/JNZ test the accumulator directly). 8085: S, Z, AC, P, CY.", sec=S)
P("Do the two instruction sequences mean the same?\n1. BACK: DEC R0\n   JZ BACK\n2. BACK: DJNZ R0, BACK",
  ["Yes", "No", "Can't be determined", "Yes, and the second one is preferred"], 1,
  "==No==. DJNZ loops while R0 ≠ 0. In the 8051, DEC R0 affects no flags and JZ tests the ACCUMULATOR (and loops when it is zero) — so sequence 1 does something different.", sec=S)
P("What is the maximum operating frequency of the 8085 microprocessor?",
  ["3 MHz", "14 MHz", "15 MHz", "6 MHz"], 0,
  "Basic 8085A: ==3 MHz== clock (crystal 6 MHz, divided by 2 internally). 8085A-2: 5 MHz.", sec=S)
