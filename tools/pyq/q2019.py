# TNPSC AE (Electrical) 2019 technical paper (CEELE/19). P(question, options in paper order, answer index, explanation, fig, sec)
# fig = (page, x0, y0, x1, y1) in 1/3-scale coordinates of the 300-dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))
EC, EMF, MI, CS, EM, PS, AD, PE, DP, RE = ("Electric Circuits", "Electric & Magnetic Fields", "Measurements & Instrumentation",
  "Control Systems", "Electrical Machines", "Power Systems", "Analog & Digital Electronics", "Power Electronics & Drives",
  "Digital Processors & Communication", "Renewable Energy")

S = EC
P("The voltage source is represented as shown in the figure (50∠30° V in series with 1 + j√3 Ω). The equivalent current source is",
  ["25∠−60° A in parallel with 1 + j√3 Ω", "25∠30° A in parallel with 1 + j√3 Ω", "25∠−30° A in parallel with 1 + j√3 Ω", "25∠60° A in parallel with 1 + j√3 Ω"], 2,
  "Source transformation: I = V/Z, with the same Z in parallel.\nZ = 1 + j√3 = 2∠60° Ω → I = 50∠30°/2∠60° = ==25∠−30° A in parallel with 1 + j√3 Ω==.\n• The current arrow points towards the terminal that was + of the voltage source.", fig=(3, 245, 103, 535, 214), sec=S)
P("The unit of reactive power is",
  ["VA", "VAR", "W", "kWh"], 1,
  "Reactive power Q = VI sin φ is measured in ==VAR== (volt-ampere reactive).\n• Apparent power S = VI → VA; real power P = VI cos φ → W; energy → kWh.\n• S^{2} = P^{2} + Q^{2}.", sec=S)
P("The voltage marked V_{x} is given by",
  ["5 V", "30 V", "3 V", "1 V"], 0,
  "The 6 A source pushes current through the 5 Ω (series with a current source, so it does not affect the node). Let V_{x} be the node voltage across the 1 Ω.\nKCL: 6 = V_{x}/1 + (V_{x} − 3)/2 → 1.5V_{x} = 7.5 → V_{x} = ==5 V==.\n• The 3 Ω across the 3 V source does not change V_{x}.", fig=(3, 210, 640, 520, 785), sec=S)
P("The condition AD − BC = 1 for a two port network implies that the network is a",
  ["Reciprocal network", "Lumped element network", "Lossless network", "Unilateral element network"], 0,
  "For ABCD parameters, ==reciprocity== means AD − BC = 1.\n• Symmetry: A = D.\n• Z-parameters: reciprocal if Z_{12} = Z_{21}; symmetric if Z_{11} = Z_{22}.\n• h-parameters: reciprocal if h_{12} = −h_{21}.", sec=S)
P("The current through an inductor is given by",
  ["(1/L)∫_{t0}^{t} V(t)dt + i(t_{0})", "L dV/dt", "L∫_{t0}^{t} V(t)dt + i(t_{0})", "(1/L) dV/dt"], 0,
  "v = L di/dt → ==i(t) = (1/L)∫_{t0}^{t} v dt + i(t_{0})==.\n• Capacitor: i = C dv/dt; v = (1/C)∫i dt + v(t_{0}).\n• Inductor current and capacitor voltage cannot change instantly.", sec=S)
P("In a balanced Y–Y circuit, V_{an} = V_{p}∠0°, V_{bn} = V_{p}∠−120°, V_{cn} = V_{p}∠+120°. The line voltages are",
  ["V_{ab} = √3V_{p}∠0°, V_{bc} = √3V_{p}∠−120°, V_{ca} = √3V_{p}∠+120°", "V_{ab} = √3V_{p}∠30°, V_{bc} = √3V_{p}∠−90°, V_{ca} = √3V_{p}∠−210°",
   "V_{ab} = V_{p}∠30°, V_{bc} = V_{p}∠−90°, V_{ca} = V_{p}∠−210°", "V_{ab} = V_{p}∠30°, V_{bc} = V_{p}∠90°, V_{ca} = V_{p}∠210°"], 1,
  "For positive (abc) sequence each line voltage is √3 times the phase voltage and leads it by 30°:\n==V_{ab} = √3V_{p}∠30°, V_{bc} = √3V_{p}∠−90°, V_{ca} = √3V_{p}∠−210°== (−210° = +150°).\n• Star: V_{L} = √3V_{ph}, I_{L} = I_{ph}. Delta: V_{L} = V_{ph}, I_{L} = √3I_{ph} (lagging by 30°).", sec=S)
P("The effective value of a periodic signal is its",
  ["Average value", "Maximum value", "Root mean square value", "Peak-Peak value"], 2,
  "The effective value is the DC value that gives the same heating → ==RMS value==.\n• Sine: V_{rms} = V_{m}/√2 = 0.707V_{m}; V_{avg} (half cycle) = 0.637V_{m}.\n• Form factor = rms/avg = 1.11; peak factor = 1.414.", sec=S)
P("The primary and secondary of an autotransformer are coupled",
  ["Conductively alone", "Magnetically alone", "Magnetically and conductively", "Neither magnetically nor conductively"], 2,
  "An autotransformer has one winding common to both sides, so power goes across ==both conductively and magnetically (inductively)==.\n• Saving of copper = K (transformation ratio) × copper of a two-winding transformer.\n• Drawback: no electrical isolation.", sec=EM)
P("The average power consumed by any network composed of ideal inductors and capacitors is",
  ["∞", "0", "½VI cos φ", "VI"], 1,
  "Ideal L and C only store and return energy: φ = ±90° → P = VI cos 90° = ==0==.\n• Only resistance consumes real (average) power.", sec=S)

S = EMF
P("The value of div D at the origin, if D = e^{−x} sin y a_{x} − e^{−x} cos y a_{y} + 2z a_{z}, is",
  ["1", "0", "2", "4"], 2,
  "∇·D = ∂(e^{−x} sin y)/∂x + ∂(−e^{−x} cos y)/∂y + ∂(2z)/∂z = −e^{−x} sin y + e^{−x} sin y + 2 = ==2== (everywhere, including the origin).\n• ∇·D = ρ_{v} (Gauss's law in point form).", sec=S)
P("If r = x a_{x} + y a_{y} + z a_{z} is the position vector of point (x, y, z) and r = |r|, which of the following is incorrect?",
  ["∇r = r/r", "∇ · r = 1", "∇^{2}(r · r) = 6", "∇ × r = 0"], 1,
  "∇·r = ∂x/∂x + ∂y/∂y + ∂z/∂z = 3, so ==∇·r = 1 is incorrect==.\nThe others hold: ∇r = r/r (unit vector), ∇^{2}(x^{2} + y^{2} + z^{2}) = 2 + 2 + 2 = 6, ∇ × r = 0.", sec=S)
P("A disc (large sheet) is uniformly charged with charge density σ C/m^{2}. The electric field of the disc is given by",
  ["E = 2εσ", "E = σ/2ε", "E = σε/2", "E = 2σ/ε"], 1,
  "For an infinite sheet of charge, Gauss's law gives ==E = σ/2ε==, the same at all distances, normal to the sheet.\n• Between two oppositely charged plates: E = σ/ε.\n• Line charge: E = λ/(2πεr); point charge: E = Q/(4πεr^{2}).", sec=S)
P("Which part of the magnetic path requires the largest mmf?",
  ["Coil", "Core", "Air gap", "Inductance"], 2,
  "Air has μ_{r} = 1, so its reluctance l/(μ_{0}A) is very high compared with iron (μ_{r} ≈ 1000s) → the ==air gap== needs the largest mmf.\n• mmf = Hl = Φ × reluctance.", sec=S)
P("Which of the following statements holds for the divergence of electric and magnetic fields?",
  ["Both are zero", "These are zero for static field but non zero for varying fields", "It is zero for electric flux density", "It is zero for magnetic flux density"], 3,
  "Gauss's law for magnetism: ==∇·B = 0== always (no magnetic monopoles; flux lines are closed).\n• ∇·D = ρ_{v}, which is zero only in a charge-free region.", sec=S)
P("Consider the following statements associated with the boundary condition between two media:\n1. The normal component of B is continuous at the surface of discontinuity.\n2. The normal component of D may or may not be continuous.\nWhich statements are correct?",
  ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2,
  "B_{1n} = B_{2n} always. D_{1n} − D_{2n} = ρ_{s}: continuous only when there is no surface charge → ==both 1 and 2 are correct==.\n• Tangential E is always continuous; tangential H is continuous unless there is a surface current K.", sec=S)
P("If E is the electric field intensity, then ∇ · (∇ × E) is equal to",
  ["E", "|E|", "Null vector", "Zero"], 3,
  "Divergence of any curl is identically zero, and divergence gives a scalar → ==zero== (a scalar zero, not a null vector).\n• curl of a gradient is the null vector: ∇ × (∇V) = 0.", sec=S)
P("The inductance of a solenoid of length 1000 mm uniformly wound with 3000 turns on a cylindrical paper tube of 60 mm diameter is",
  ["3.2 μH", "3.2 mH", "32 mH", "3.2 H"], 2,
  "L = μ_{0}N^{2}A/l; A = π(0.03)^{2} = 2.83 × 10^{−3} m^{2}.\nL = 4π × 10^{−7} × 9 × 10^{6} × 2.83 × 10^{−3}/1 ≈ 0.032 H = ==32 mH==.\n• L ∝ N^{2}A/l.", sec=S)
P("Two equal point charges of 20 nC are located at x = 2 m and x = 3 m respectively. What is the potential at the origin?",
  ["270 V", "200 V", "261 V", "0 V"], 2,
  "Worked out exactly: V = (1/4πε_{0}) Σ q/r = 9 × 10^{9} × 20 × 10^{−9} × (1/2 + 1/3) = 180 × 0.833 = 150 V.\nNo printed option matches 150 V, so this booklet question has a misprint in its data. The answer key for this paper gives ==(C) 261 V==, which is kept here; remember the method — it is what the exam tests.\n• Potential is a scalar: add the contributions of all charges algebraically.\n• V = Q/(4πε_{0}r); 1/(4πε_{0}) = 9 × 10^{9}.", sec=S)
P("The energy stored in a capacitor in terms of charge and voltage is",
  ["W = 2QV", "W = ½QV", "W = ½QV^{2}", "W = ½Q^{2}V"], 1,
  "==W = ½QV== = ½CV^{2} = Q^{2}/2C.\n• Energy density in the field: w = ½εE^{2} J/m^{3}.", sec=S)

S = MI
P("A dual beam CRO uses",
  ["Electronic switch", "Two electron guns", "One electron gun", "Two time base generator circuit"], 1,
  "A dual-beam CRO has ==two electron guns== (two separate beams), so two fast signals can be seen at the same time.\n• A dual-trace CRO has one gun and uses an electronic switch (chopped/alternate mode).", sec=S)
P("The range of an ammeter can be extended by the use of a",
  ["Shunt in series", "Shunt in parallel", "Inductance in series", "Capacitor in series"], 1,
  "A low resistance ==shunt in parallel== bypasses most of the current: R_{sh} = R_{m}/(m − 1), m = I/I_{m}.\n• Voltmeter range is extended with a high series multiplier: R_{s} = R_{m}(m − 1).", sec=S)
P("AC meters indicate",
  ["Maximum value", "Average value", "RMS value", "Crest value"], 2,
  "AC ammeters and voltmeters are calibrated to read the ==RMS value==.\n• A PMMC rectifier meter responds to the average but its scale is marked in rms for sine waves (× form factor 1.11).", sec=S)
P("The Q meter works on the principle of",
  ["Mutual inductance", "Self inductance", "Series resonance circuit", "Parallel resonance circuit"], 2,
  "At ==series resonance== the voltage across C is Q times the applied voltage, so V_{C} directly reads Q.\n• Q = ωL/R = 1/(ωCR) = V_{C}/V.", sec=S)
P("The bridge used for measurement of capacitance is",
  ["Schering Bridge", "Wheat stone Bridge", "Wien's Bridge", "Hay's Bridge"], 0,
  "The ==Schering bridge== measures capacitance and dielectric loss (tan δ), especially at high voltage.\n• Wien's bridge: frequency; Hay's: high-Q inductance; Wheatstone: medium resistance.", sec=S)
P("Match List I with List II:\n(a) Anderson Bridge (b) Kelvin Bridge (c) Schering Bridge (d) Wheat stone Bridge\n1. Low resistance measurement 2. Medium resistance measurement 3. Inductance measurement 4. Capacitance measurement",
  ["(a)4 (b)2 (c)3 (d)1", "(a)3 (b)2 (c)4 (d)1", "(a)3 (b)1 (c)4 (d)2", "(a)4 (b)1 (c)3 (d)2"], 2,
  "Anderson → inductance (3); Kelvin double bridge → low resistance (1); Schering → capacitance (4); Wheatstone → medium resistance (2).\nAnswer: ==(a)3 (b)1 (c)4 (d)2==\n• High resistance: megger, loss-of-charge method.", sec=S)
P("The deflecting torque in a measuring instrument can be produced by",
  ["Gravity control", "Spring control", "Air friction", "Magnetically"], 3,
  "Deflecting torque comes from an effect of the current — ==magnetic==, electrodynamic, thermal, electrostatic or induction effect.\n• Spring/gravity → controlling torque; air/fluid friction, eddy current → damping torque.", sec=S)
P("A megger is a combination of",
  ["Motor and generator", "Generator and voltmeter", "Generator and Ammeter", "Generator and ohm meter"], 3,
  "A megger = a hand-driven DC ==generator plus an ohmmeter== (cross-coil, deflection ∝ V/I) → reads insulation resistance directly in MΩ.\n• Generator voltage: 500 V–5 kV.", sec=S)
P("The meter constant of an energy meter is given by",
  ["Rev/kW", "Rev/kWh", "Rev/watt", "Rev/Joule"], 1,
  "Meter constant = number of disc ==revolutions per kWh== (e.g. 1200 rev/kWh).\n• Energy recorded = revolutions/meter constant.", sec=S)
P("The two wattmeter method of 3 phase power measurement can be used for",
  ["Only balanced load", "Only unbalanced load", "Both Balanced and unbalanced load", "Star connected loads"], 2,
  "W_{1} + W_{2} = total power in any 3-phase, 3-wire system → ==both balanced and unbalanced loads== (star or delta).\n• Power factor can be found from the readings only for a balanced load: tan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}).", sec=S)
P("The internal resistance of an ammeter should be",
  ["Medium", "High", "Small", "Infinity"], 2,
  "An ammeter is in series, so its resistance must be ==very small== to avoid changing the circuit current.\n• Voltmeter resistance should be very high (ideally infinite).", sec=S)

S = CS
P("If the gain of a critically damped system is increased, it will behave as",
  ["Oscillatory", "critically damped", "Overdamped", "Underdamped"], 3,
  "For a second-order loop with gain K, ζ ∝ 1/√K. Raising K above the critical value lowers ζ below 1 → ==under damped==.\n• K lower → ζ > 1 over damped.", sec=S)
P("In pneumatic control systems, the control valve used as the final control element converts",
  ["Pressure signal to electric signal", "Pressure signal to position change", "electric signal to pressure signal", "Position change to Pressure signal"], 1,
  "The pneumatic diaphragm actuator turns the air ==pressure signal into a valve stem position change==, which sets the flow.\n• Standard pneumatic signal: 3–15 psi (0.2–1 kg/cm^{2}); electrical: 4–20 mA.\n• I/P converter: current → pressure.", sec=S)
P("______ directly converts temperature into voltage.",
  ["Thermocouple", "Potentiometer", "Gear train", "LVDT"], 0,
  "A ==thermocouple== produces an emf from a temperature difference (Seebeck effect) — an active transducer.\n• RTD and thermistor change resistance (passive).\n• LVDT: displacement → voltage.", sec=S)
P("The number of positive real roots of the characteristic equation s^{2} − 2s + 2 = 0 is",
  ["1", "2", "0", "cannot be obtained"], 2,
  "s = [2 ± √(4 − 8)]/2 = 1 ± j1 → complex roots, so ==0== positive real roots (but two roots with positive real part — the system is unstable).\n• Routh: number of sign changes in the first column = number of right half plane roots (here 2).", sec=S)
P("The system shown in the figure is",
  ["Stable", "Unstable", "Conditionally stable", "Stable for input u_{1}, but unstable for input u_{2}"], 3,
  "From u_{1}: the (s − 1) of the forward block cancels the pole of the feedback block, and y/u_{1} has only left-half-plane poles → bounded output.\nFrom u_{2}: the input goes straight into the 1/(s − 1) block, so its pole at s = +1 is not cancelled and the signal inside the loop (at the output of that block) grows without limit → ==stable for input u_{1}, but unstable for input u_{2}==.\n• A right-half-plane pole–zero cancellation hides an unstable mode; the system is not internally stable.", fig=(9, 200, 108, 560, 245), sec=S)
P("Which of the following signals is a bounded signal?",
  ["e^{2t}", "t", "e^{−3t}", "e^{t} sin t"], 2,
  "==e^{−3t}== decays to zero (for t ≥ 0 it never exceeds 1). e^{2t}, t and e^{t} sin t grow without limit.\n• BIBO stability: every bounded input gives a bounded output.", sec=S)
P("In the system shown in the figure, the input x(t) = sin ωt (ω = 1 rad/s). In the steady state the response y(t) will be",
  ["(1/√2) sin(t − 45°)", "(1/√2) sin(t + 45°)", "sin(t − 45°)", "sin(t + 45°)"], 1,
  "G(jω) = jω/(1 + jω). At ω = 1: |G| = 1/√2; ∠G = 90° − 45° = +45°.\ny(t) = ==(1/√2) sin(t + 45°)== — the output leads, because s/(s + 1) is a high-pass (lead) network.\n• Steady-state sinusoidal response: y = |G(jω)| sin(ωt + ∠G(jω)).", fig=(9, 270, 545, 525, 610), sec=S)
P("A second order system has transfer function G(s) = (s/a)(s + a)/[(s + 1)(s + 16)]. The value of a steady state error such that the position error constant is 100 is",
  ["2", "0.5", "4", "−0.5"], 3,
  "As printed, the data of this question are incomplete (G(0) works out to 0, so K_{p} cannot be 100), and it cannot be solved exactly. The answer key for this paper gives ==(D) −0.5==, which is kept here.\nWhat the exam tests: K_{p} = lim_{s→0} G(s)H(s) and, for a unit step, e_{ss} = 1/(1 + K_{p}). With K_{p} = 100, e_{ss} = 1/101 ≈ 0.0099.\n• K_{v} = lim sG(s); K_{a} = lim s^{2}G(s).", sec=S)
P("The position and velocity errors of a type-2 system are",
  ["Constant, constant", "Constant, infinity", "Zero, constant", "Zero, zero"], 3,
  "Type 2 → K_{p} = ∞ and K_{v} = ∞, so the step (position) error and ramp (velocity) error are both ==zero, zero==; only the acceleration error is constant (1/K_{a}).\n• Type 0: constant, ∞, ∞. Type 1: 0, constant, ∞.", sec=S)

S = EM
P("Point out the WRONG statement. The blocked rotor test on a 3-phase induction motor helps to find",
  ["Short-circuit current with normal voltage", "Short-circuit power factor", "Fixed losses", "Motor resistance as referred to stator"], 2,
  "The blocked rotor test (reduced voltage, rated current) gives copper loss, equivalent R and X and short-circuit p.f. ==Fixed (core + mechanical) losses come from the no-load test==, so (C) is wrong.\n• No-load test → R_{0}, X_{0}, fixed losses.", sec=S)
P("The starting torque of a capacitor-start induction-run motor is directly related to the phase angle α between its two winding currents by the relation",
  ["cos α", "sin α", "tan α", "sin α/2"], 1,
  "T_{st} = K I_{m} I_{a} ==sin α==, maximum when the currents are 90° apart.\n• Capacitor-start gives α ≈ 80–90° (high starting torque); resistance split-phase gives only ≈ 25–30°.", sec=S)
P("When the applied rated voltage per phase is reduced by one-half, the starting torque of a squirrel cage induction motor becomes ______ of the starting torque with full voltage",
  ["1/2", "1/4", "1/√2", "√3/2"], 1,
  "T ∝ V^{2} → (½)^{2} = ==1/4==.\n• Star–delta starter: V_{ph} = V/√3 → starting torque and current from supply become 1/3.\n• Autotransformer with tapping x: T_{st} ∝ x^{2}.", sec=S)
P("An induction motor has a rotor resistance of 0.02 Ω and a standstill reactance of 0.1 Ω. The value of the total resistance of the starter for the rotor circuit for maximum torque to be exerted at starting is",
  ["0.002 Ω", "5 Ω", "0.12 Ω", "0.08 Ω"], 3,
  "Maximum torque at start (s = 1) needs R_{2} + R_{ext} = X_{2} = 0.1 Ω → external starter resistance = 0.1 − 0.02 = ==0.08 Ω==.\n• Slip at maximum torque s_{m} = R_{2}/X_{2}; maximum torque itself does not depend on R_{2}.", sec=S)
P("Crawling of an induction motor is due to",
  ["Space harmonics in the stator teeth", "The number of teeth on stator being equal to number teeth on rotor", "The fluctuation in load torque", "Unequal distribution of winding"], 0,
  "Crawling — the motor runs steadily at about 1/7 of synchronous speed — is caused by ==space harmonics== (mainly the 5th and 7th) in the air-gap field.\n• Equal numbers of stator and rotor slots cause cogging (magnetic locking), not crawling.\n• Remedies: skewing the rotor, chorded windings, proper slot combination.", sec=S)
P("The rotor slots are slightly skewed in a squirrel cage induction motor to",
  ["Increase the strength of the rotor bars", "Reduce the magnetic hum and locking tendency of the rotor", "Economize the copper to be used", "Provide ease of fabrication"], 1,
  "Skewing ==reduces magnetic hum (noise) and the locking (cogging) tendency== and also helps against crawling.\n• Side effect: slightly higher rotor resistance and leakage reactance.", sec=S)
P("A transformer having 1000 primary turns is connected to a 250 V a.c. supply. For a secondary voltage of 400 V, the number of secondary turns should be",
  ["1600", "250", "400", "1250"], 0,
  "V_{2}/V_{1} = N_{2}/N_{1} → N_{2} = 1000 × 400/250 = ==1600 turns==.\n• Volts per turn = 250/1000 = 0.25 V.", sec=S)
P("The peripheral speed of a 4 pole wave wound dc machine which has an armature of 25 cm diameter and runs at 1200 rpm is",
  ["7.85 m/s", "15.7 m/s", "31.4 m/s", "62.8 m/s"], 1,
  "v = πDN/60 = π × 0.25 × 1200/60 = ==15.7 m/s== (poles and winding type do not matter).", sec=S)
P("In a DC motor the unidirectional torque is produced with the help of",
  ["Brushes", "Commutator", "End plates", "Both (A) and (B)"], 3,
  "The ==commutator with the brushes== reverses the current in each conductor as it passes from one pole to the next, so the torque stays in one direction.\n• In a generator the same pair rectifies the alternating emf into DC.", sec=S)
P("Maximum efficiency occurs in a separately excited DC generator when the terminal voltage is 220 V and the induced EMF is 240 V. The armature resistance is 0.2 Ω. The stray losses will be",
  ["1000 W", "2000 W", "3000 W", "4000 W"], 1,
  "I_{a} = (240 − 220)/0.2 = 100 A → armature copper loss = 100^{2} × 0.2 = 2000 W.\nAt maximum efficiency, variable loss = constant (stray) loss → stray losses = ==2000 W==.", sec=S)

S = PS
P("A star connected synchronous machine with its neutral grounded through a reactance x_{n} and winding zero sequence reactance x_{0} experiences a single line to ground fault through an impedance x_{f}. The total zero sequence impedance is",
  ["x_{0} + x_{n} + x_{f}", "x_{0} + 3x_{n} + x_{f}", "x_{0} + 3(x_{n} + x_{f})", "3(x_{0} + x_{n} + x_{f})"], 2,
  "Zero-sequence current 3I_{a0} flows through both the neutral reactance and the fault impedance, so each appears three times: Z_{0,total} = ==x_{0} + 3(x_{n} + x_{f})==.\n• SLG fault current I_{f} = 3E/(Z_{1} + Z_{2} + Z_{0} + 3Z_{n} + 3Z_{f}).", sec=S)
P("Which of the following is true?",
  ["MHO relay is a non-directional relay", "All impedance relays are directional relays", "A reactance relay needs a MHO relay as a starting relay", "Reactance relays are never preferred for ground fault relaying"], 2,
  "A reactance relay is non-directional and would operate on load, so ==a MHO unit is used as its starting (directional) element==.\n• MHO relay is inherently directional; a plain impedance relay is non-directional.\n• Reactance relay is preferred for ground faults and short lines (not affected by arc resistance).", sec=S)
P("For visual critical voltage, breakdown must extend from the conductor surface to a distance of (δ = air density factor, r = conductor radius in cm)",
  ["r(1 + 0.3/√(δr))", "r + 0.3/√(δr)", "√(δr)(1 + 0.3r)", "√r(1 + 0.3/δr)"], 0,
  "Peek: for visible corona the gradient at a distance (0.3√r/√δ) from the surface must reach g_{0}, i.e. breakdown spreads to radius ==r(1 + 0.3/√(δr))== (the booklet prints δ like an 8).\n• V_{v} = g_{0}δ m_{v} r(1 + 0.3/√(δr)) ln(d/r), g_{0} = 21.1 kV_{rms}/cm.\n• Disruptive critical voltage V_{c} = g_{0}δ m_{0} r ln(d/r).", sec=S)
P("A synchronous generator is supplying power to an infinite bus through a transmission line. If a shunt capacitor is added near the middle of the line, the steady state stability limit will",
  ["increase", "decrease", "remain unaltered", "become zero"], 0,
  "A mid-point shunt capacitor supports the voltage and reduces the effective transfer reactance, so P_{max} = EV/X ==increases==.\n• Other ways: series capacitors, bundled conductors, double-circuit lines, higher voltage.", sec=S)
P("A single line to ground fault occurs on a three-phase isolated neutral system with a line to neutral voltage of V kV. The potentials of the healthy phases rise to a value equal to",
  ["√2 V kV", "√3 V kV", "3V kV", "(1/√3) V kV"], 1,
  "With an isolated neutral, the faulted phase goes to earth potential and the neutral shifts, so the healthy phases rise to the line voltage = ==√3 V kV==.\n• Capacitive charging current in the fault = 3 times the normal per-phase charging current → arcing grounds.\n• Remedy: earthing the neutral (Peterson coil: X_{L} = 1/(3ωC)).", sec=S)
P("Suspension insulators are used when the transmission voltage is",
  ["high", "low", "fluctuating", "steady"], 0,
  "Above about 33 kV pin insulators become large and costly, so strings of ==suspension insulators== (one disc ≈ 11 kV) are used for high voltages.\n• String efficiency = V/(n × V_{disc nearest conductor}); improved by guard ring and longer cross-arms.", sec=S)
P("Which one of the following is NOT true in HVDC transmission?",
  ["Corona loss is much more in HVDC transmission", "The power transmission capability of a bipolar line is almost the same as that of a single-circuit ac line", "An HVDC link can operate between two ac systems whose frequencies need not be equal", "There is no distance limitation for HVDC transmission by underground cable"], 0,
  "DC has no peak above its working value and no skin effect, so ==corona loss is less, not more, in HVDC== → (A) is not true.\n• HVDC: asynchronous link between grids, no charging current (no distance limit for cables), fewer conductors, no stability limit.\n• Drawbacks: costly converter stations, harmonics, needs reactive power, DC breakers difficult.", sec=S)
P("Which one of the following matrices reveals the topology of the power system network?",
  ["Bus incidence matrix", "Primitive impedance matrix", "Primitive admittance matrix", "Bus impedance matrix"], 0,
  "Incidence matrices (bus incidence A, branch-path, etc.) show only how elements are connected → ==bus incidence matrix== reveals the topology.\n• Y_{bus} = A^{T}[y]A, where [y] is the primitive admittance matrix (element values only).", sec=S)
P("For which of the following reasons is a differential relay biased to avoid maloperation when used for transformer protection?\n(1) Saturation of CTs (2) Mismatch of CT ratios (3) Difference in connection of both sides (4) Current setting multiplier",
  ["1 and 4", "1 and 2", "2, 3 and 4", "1, 2 and 3"], 1,
  "Bias (percentage) restraint lets the relay tolerate spill current from ==CT saturation and CT ratio mismatch== (including on-load tap changing) during through faults → 1 and 2.\n• The phase shift between star and delta sides is corrected by connecting the CTs in the opposite way (Y–Δ), not by biasing.\n• Magnetising inrush is blocked with 2nd-harmonic restraint.", sec=S)
P("In a power system with negligible resistance, the fault current at a point is 8.0 pu. The series reactance to be included at the fault point to limit the short-circuit current to 5.0 pu is",
  ["3.0 pu", "0.2 pu", "0.125 pu", "0.075 pu"], 3,
  "With E = 1 pu: present X = 1/8 = 0.125 pu; required X = 1/5 = 0.2 pu → extra series reactance = 0.2 − 0.125 = ==0.075 pu==.\n• Current-limiting reactors: generator, feeder and bus-bar (ring/tie-bar) reactors.", sec=S)

S = AD
P("Express the following Boolean expression using exclusive-OR and AND operators: F = AB′CD′ + A′BCD′ + AB′C′D + A′BC′D",
  ["F = (A ⊕ C)(B ⊕ D)", "F = (A ⊕ B)(C ⊕ D)", "F = (A ⊕ D)(B ⊕ C)", "F = (AB) ⊕ (CD)"], 1,
  "Group: F = (AB′ + A′B)CD′ + (AB′ + A′B)C′D = (AB′ + A′B)(CD′ + C′D) = ==(A ⊕ B)(C ⊕ D)==.\n• X ⊕ Y = XY′ + X′Y; X ⊙ Y = XY + X′Y′.", sec=S)
P("Direct coupled amplifiers are used to amplify",
  ["low frequencies", "very low frequencies", "high frequencies", "very high frequencies"], 1,
  "With no coupling capacitors, a direct-coupled amplifier passes DC and ==very low frequencies== (e.g. thermocouple, photocell signals).\n• Drawback: drift with temperature.\n• RC coupling: audio; transformer coupling: impedance matching; tuned: radio frequencies.", sec=S)
P("The d.c. load line of a transistor circuit is a",
  ["graph between I_{C} and V_{CC}", "graph between I_{C} and I_{B}", "graph between I_{C} and V_{CE}", "graph between I_{B} and V_{CE}"], 2,
  "The DC load line is drawn on the output characteristics: ==I_{C} versus V_{CE}==, from V_{CE} = V_{CC} (I_{C} = 0) to I_{C} = V_{CC}/R_{C} (V_{CE} = 0).\n• The Q-point is where it meets the I_{B} curve; best near the middle for faithful amplification.", sec=S)
P("If the input impedance of an amplifier is Z_{in} without feedback, then with negative voltage feedback its value is",
  ["Z_{in}(1 + A_{v}m_{v})", "Z_{in}/(1 + A_{v}m_{v})", "(1 + A_{v}m_{v})/Z_{in}", "Z_{in}(1 − A_{v}m_{v})"], 0,
  "Negative voltage feedback (voltage-series: the feedback voltage is in series with the input) opposes the input, so less input current flows → input impedance rises to ==Z_{in}(1 + A_{v}m_{v})==.\n• Output impedance falls to Z_{out}/(1 + A_{v}m_{v}); gain falls to A_{v}/(1 + A_{v}m_{v}); bandwidth rises.\n• Shunt (current) mixing would lower the input impedance instead.", sec=S)
P("The maximum overall efficiency of a transformer-coupled class-A amplifier is",
  ["78.5%", "85%", "25%", "50%"], 3,
  "Transformer coupling removes the DC loss in R_{C}, raising the class-A maximum to ==50%==.\n• Series-fed (resistive) class A: 25 %; class B push-pull: 78.5 %; class C: above 90 %.", sec=S)
P("In a half wave rectifier, the peak value of the a.c. voltage across the secondary of the transformer is 20√2 V. If no filter circuit is used, the maximum d.c. voltage across the load will be",
  ["28.28 V", "25 V", "14.14 V", "9 V"], 3,
  "V_{dc} = V_{m}/π = 28.28/π ≈ ==9 V==.\n• Full wave: 2V_{m}/π. Ripple factor: half wave 1.21, full wave 0.48.\n• Efficiency: half wave 40.6 %, full wave 81.2 %.", sec=S)
P("The current through the zener diode in the given figure is",
  ["33 mA", "3.3 mA", "2 mA", "0 mA"], 2,
  "The zener has V_{Z} = 3.3 V and R_{Z} = 0.1 kΩ, and the output is 3.5 V. So the zener current is I_{Z} = (3.5 − 3.3)/100 Ω = ==2 mA==.\n• Zener model: V = V_{Z} + I_{Z}R_{Z} (ideal zener R_{Z} = 0).", fig=(13, 180, 708, 650, 885), sec=S)
P("What is the maximum range of memory that can be accessed using 10 address lines?",
  ["1000 bytes", "2048 bytes", "1024 bytes", "100 bytes"], 2,
  "2^{10} = ==1024 locations== (1 KB for byte-wide memory).\n• 16 address lines (8085) → 64 KB; 20 lines (8086) → 1 MB.", sec=S)
P("Match the logic family with its characteristic:\n(a) TTL (b) ECL (c) NMOS (d) CMOS\n1. Maximum power dissipation 2. Highest packing density 3. Least power dissipation 4. Saturated logic",
  ["(a)1 (b)4 (c)2 (d)3", "(a)1 (b)4 (c)3 (d)2", "(a)4 (b)1 (c)2 (d)3", "(a)4 (b)1 (c)3 (d)2"], 2,
  "TTL → saturated logic (4); ECL → maximum power (1); NMOS → highest packing density (2); CMOS → least power (3).\nAnswer: ==(a)4 (b)1 (c)2 (d)3==\n• ECL is the fastest (non-saturated) family.", sec=S)
P("A JFET has the following parameters: I_{DSS} = 32 mA, V_{GS(off)} = −8 V, V_{GS} = −4.5 V. Calculate the drain current.",
  ["0.6125 mA", "6.125 mA", "61.25 mA", "0.06125 mA"], 1,
  "Shockley: I_{D} = I_{DSS}(1 − V_{GS}/V_{GS(off)})^{2} = 32(1 − 4.5/8)^{2} = 32 × 0.4375^{2} = ==6.125 mA==.\n• g_{m0} = 2I_{DSS}/|V_{P}|; g_{m} = g_{m0}(1 − V_{GS}/V_{P}).", sec=S)

S = PE
P("A four quadrant operation requires",
  ["two full converters in series", "two full converters connected back to back", "two full converters connected in parallel", "two semiconverters connected back to back"], 1,
  "A dual converter — ==two full converters connected back to back (anti-parallel)== — gives both polarities of voltage and current → four-quadrant operation.\n• A single full converter: two quadrants (rectifying and inverting); semiconverter: one quadrant.", sec=S)
P("The output ripple frequency is 'x' times the input supply frequency in a 3φ full wave AC to DC converter. The value of 'x' is",
  ["2", "3", "6", "12"], 2,
  "A 3-phase full-wave bridge gives a 6-pulse output → ripple frequency = ==6f== (300 Hz for 50 Hz).\n• 1-φ full wave: 2f; 3-φ half wave: 3f; 12-pulse: 12f.", sec=S)
P("Consider the phase controlled converter shown in the figure (230 V rms, 50 Hz, R load). The thyristor is fired at an angle α in every positive half of the input voltage. If the peak value of the instantaneous output voltage is 230 V, then the firing angle α is close to",
  ["45°", "135°", "90°", "185°"], 1,
  "V_{m} = 230√2 = 325 V. If α < 90°, the output would still reach the full 325 V peak. A peak of only 230 V means the SCR is fired after 90°, at the instant v = 230 V: 325 sin α = 230 → sin α = 0.707 → α = ==135°==.", fig=(14, 205, 745, 520, 880), sec=S)
P("A power diode is in the forward conduction mode and the forward current is now decreased. The reverse recovery time of the diode is t_{rr} and the rate of fall of diode current is di/dt. What is the stored charge?",
  ["(di/dt) t_{rr}", "½(di/dt) t_{rr}^{2}", "(di/dt) t_{rr}^{2}", "½(di/dt) t_{rr}"], 1,
  "Q_{rr} = ½ I_{RM} t_{rr}; with I_{RM} ≈ (di/dt) t_{rr} (abrupt recovery, t_{b} small) → ==Q_{rr} = ½(di/dt) t_{rr}^{2}==.\n• Hence t_{rr} = √(2Q_{rr}/(di/dt)) and I_{RM} = √(2Q_{rr} di/dt).\n• Softness factor = t_{b}/t_{a}.", fig=(15, 272, 175, 565, 390), sec=S)
P("Which of the following devices does not have a negative resistance characteristic?",
  ["UJT", "Tunnel diode", "SCR", "FET"], 3,
  "UJT (between peak and valley), tunnel diode and SCR (during switching from forward blocking to conduction) all show negative resistance. The ==FET== does not.\n• Negative-resistance devices are used in relaxation oscillators.", sec=S)
P("A 3 phase wound rotor induction motor is controlled by a chopper controlled resistance in the rotor circuit. A resistance of 2 Ω is connected in the rotor circuit and a resistance of 4 Ω is additionally connected during OFF periods of the chopper. The OFF period of the chopper is 4 ms. The average resistance in the rotor circuit for a chopper frequency of 200 Hz is",
  ["26/5 Ω", "24/5 Ω", "18/5 Ω", "16/5 Ω"], 0,
  "T = 1/200 = 5 ms; T_{off} = 4 ms. The 4 Ω is in circuit only during OFF.\nR_{avg} = 2 + 4 × (T_{off}/T) = 2 + 4 × 0.8 = 5.2 Ω = ==26/5 Ω==.\n• Static rotor resistance control: R_{eff} = R(1 − D), D = duty cycle of the chopper.", sec=S)
P("A 1φ AC voltage regulator feeding a pure R-load has a load voltage of 200 V RMS when fed from a source of 250 V RMS. The input power factor of the controller is",
  ["0.64", "0.8", "0.894", "0.75"], 1,
  "Input power = V_{o}^{2}/R; input VA = V_{s} × I_{o} = V_{s}V_{o}/R.\np.f. = V_{o}/V_{s} = 200/250 = ==0.8==.\n• For AC voltage controllers with R load, input p.f. = V_{o,rms}/V_{s,rms} (lagging, falls as α increases).", sec=S)
P("A full bridge converter supplying an RLE load is shown. The firing angle is 120°, the supply voltage is v = 200π sin(100πt) V, R = 20 Ω, E = 800 V. The inductance is large enough to make the current smooth. The real power fed back to the source in kW is",
  ["10 kW", "6 kW", "50 kW", "30 kW"], 1,
  "V_{m} = 200π = 628.3 V. V_{dc} = (2V_{m}/π) cos α = 400 × cos 120° = −200 V (inverting mode).\nThe 800 V battery drives the current: I = (800 − 200)/20 = 30 A.\nPower returned to the AC source = 200 × 30 = ==6 kW== (the battery gives 24 kW; 18 kW is lost in R).\n• Inversion needs α > 90° and a DC source of suitable polarity.", fig=(16, 195, 280, 570, 472), sec=S)
P("A three phase semi converter feeds the armature of a separately excited DC motor supplying a non zero torque. For steady state operation, the motor current is found to drop to zero at certain instants of time. At such instants, the output voltage is",
  ["Equal to the instantaneous value of the AC phase voltage", "Equal to the instantaneous value of the motor back EMF", "Arbitrary", "Zero"], 1,
  "When the current is zero no device conducts, so there is no drop in R or L: the terminal voltage equals the ==motor back EMF== at that instant (discontinuous conduction).\n• Discontinuous current raises the average output voltage and makes speed regulation poor.", sec=S)

S = DP
P("The initial content of register D is decimal 20. If the following 8085 program is executed, what is the final content of register D?\nMOV A, D\nRAL\nMOV D, A",
  ["decimal 10", "decimal 20", "decimal 30", "decimal 40"], 3,
  "RAL rotates A left through the carry: 20 = 0001 0100 → 0010 1000 = 40 (with CY = 0 initially) → D = ==decimal 40==.\n• A left shift multiplies by 2; RAR/RRC divide by 2.\n• RLC rotates without the carry; RAL includes the carry.", sec=S)
P("The final value of (2s + 1)/(s^{4} + 8s^{3} + 16s^{2} + s) is",
  ["∞ (infinity)", "2", "1", "0 (zero)"], 2,
  "f(∞) = lim_{s→0} sF(s) = lim (2s + 1)/(s^{3} + 8s^{2} + 16s + 1) = 1/1 = ==1==.\nIt is valid because s^{3} + 8s^{2} + 16s + 1 has all roots in the left half plane (Routh: 8 × 16 > 1).\n• The final value theorem applies only when sF(s) has no poles on the jω axis or in the right half plane.", sec=CS)
P("The magnitude function of a Butterworth low pass filter is given by",
  ["|H(jΩ)| = 1/[1 + (Ω/Ω_{c})^{2N}]^{1/2}, N = 1, 2, 3", "|H(jΩ)| = 1/[2 + (Ω/Ω_{c})^{2N}]^{1/2}, N = 1, 2, 3", "|H(jΩ)| = 1/[1 + (Ω/Ω_{c})^{2N}], N = 1, 2, 3", "|H(jΩ)| = 1/[1 + (Ω_{c}/Ω)^{2N}]^{1/2}, N = 1, 2, 3"], 0,
  "Butterworth: ==|H(jΩ)| = 1/√(1 + (Ω/Ω_{c})^{2N})== — maximally flat, monotonic, −3 dB at Ω_{c}, roll-off 20N dB/decade.\n• Poles lie on a circle of radius Ω_{c}.\n• Chebyshev: ripple in the pass band, sharper cut-off: |H|^{2} = 1/(1 + ε^{2}T_{N}^{2}(Ω/Ω_{c})).", sec=S)
P("The given discrete time system y(n) = x(−n + 2) is",
  ["dynamic, non causal and stable", "static, causal and unstable", "dynamic, causal and stable", "dynamic, non causal and unstable"], 0,
  "y(0) = x(2): the output needs a future input → non-causal, and it needs memory → dynamic. A bounded input stays bounded → stable.\nAnswer: ==dynamic, non causal and stable== (it is also time-variant because of the time reversal).", sec=S)
P("Convolve the two sequences x(n) = {1, 2, 3} and h(n) = {5, 4, 6, 2} (both starting at n = 0). Therefore x(n) * h(n) would be",
  ["{5, 14, 29, 26, 22, 6} with ↑ at 5", "{5, 14, 29, 26, 22, 6} with ↑ at 29", "{14, 5, 26, 29, 6, 22} with ↑ at 14", "{6, 22, 26, 29, 14, 5} with ↑ at 22"], 0,
  "y(0) = 1·5 = 5; y(1) = 1·4 + 2·5 = 14; y(2) = 1·6 + 2·4 + 3·5 = 29; y(3) = 1·2 + 2·6 + 3·4 = 26; y(4) = 2·2 + 3·6 = 22; y(5) = 3·2 = 6.\n==y(n) = {5, 14, 29, 26, 22, 6}==, starting at n = 0.\n• Length = 3 + 4 − 1 = 6. Check: Σy = Σx × Σh = 6 × 17 = 102 ✓.", sec=S)
P("Truncating numbers that are represented in sign-magnitude form results in a quantization error that is",
  ["negative for positive numbers", "negative for negative numbers", "positive for positive numbers", "unsymmetrical about zero"], 0,
  "Truncation in sign-magnitude reduces the magnitude, so the error is ==negative for positive numbers== (and positive for negative numbers) — symmetric about zero.\n• Two's-complement truncation: error always negative (0 to −2^{−b}).\n• Rounding: error between ±2^{−b}/2.", sec=S)
P("In digital multiplexing, the T1 carrier system is designed to accommodate",
  ["12 voice channels primarily for short distance", "24 voice channels for short distance", "48 voice channels for short distance", "64 voice channels for short distance"], 1,
  "T1 multiplexes ==24 voice channels== (8 bits × 24 + 1 framing bit = 193 bits per frame, 8000 frames/s = 1.544 Mbps).\n• European E1: 32 slots (30 voice), 2.048 Mbps.", sec=S)
P("In PCM, if the transmission path is very long, then the reconstruction of the PCM wave is done by",
  ["increasing the pulse width", "regenerative repeater stations", "increasing the pulse amplitude", "decreasing the spacing in pulses"], 1,
  "==Regenerative repeaters== spaced along the line detect each bit and send out a fresh, clean pulse, so noise does not build up — a key advantage of PCM.\n• Repeater: equaliser + timing circuit + decision device.", sec=S)
P("Which among the following is true for DMA data transfer?\n(i) The microprocessor does not execute any instructions during the hold period.\n(ii) Used for data transfer in slow I/O devices.\n(iii) The microprocessor is forced to hold on by an I/O device until the data transfer is complete.",
  ["(ii) only", "(i) and (ii)", "(i), (ii) and (iii)", "(i) and (iii)"], 3,
  "In DMA the device raises HOLD; the CPU finishes its current machine cycle, floats its buses, sends HLDA and stays idle until the transfer ends → (i) and (iii) are true. DMA is meant for fast, bulk transfer (disks), not slow devices → ==(i) and (iii)==.\n• 8085 DMA pins: HOLD (input), HLDA (output).", sec=S)

S = RE
P("For an interface between silicon and zinc oxide, often used in solar cell technology, the critical angle of refraction is",
  ["10.1°", "20.2°", "30.3°", "40.4°"], 2,
  "sin θ_{c} = n_{ZnO}/n_{Si} ≈ 2.0/3.96 ≈ 0.505 → θ_{c} ≈ ==30.3°==.\n• Total internal reflection occurs only when light goes from the denser (higher n) to the rarer medium at angles beyond θ_{c}.", sec=S)
P("Solar cells are connected in series in order to",
  ["Increase the voltage rating", "Increase the current rating", "Increase the thermal rating", "Increase the life of the cell"], 0,
  "Series connection adds voltages → ==increases the voltage rating== (same current).\n• Parallel connection adds currents.\n• Bypass diodes across series cells avoid hot spots from shading.", sec=S)
P("The typical life time of a PV system is",
  ["20 years", "25 years", "25 decades", "30 years"], 1,
  "Solar PV modules are typically rated/warranted for about ==25 years== (≈ 80 % of rated output at the end).\n• Batteries and inverters need replacement earlier (≈ 5–10 years).", sec=S)
P("The specific gravity of the electrolyte in a battery is measured by",
  ["Manometer", "Anemometer", "Hydrometer", "PH meter"], 2,
  "A ==hydrometer== measures specific gravity — the state of charge of a lead-acid battery (≈ 1.28 charged, ≈ 1.18 discharged).\n• Manometer: pressure; anemometer: wind speed.", sec=S)
P("In a lead acid battery, dilute sulphuric acid (electrolyte) approximately comprises",
  ["One part of H_{2}O, three parts of H_{2}SO_{4}", "Two parts of H_{2}O, two parts of H_{2}SO_{4}", "Three parts of H_{2}O and one part of H_{2}SO_{4}", "All H_{2}SO_{4}"], 2,
  "The electrolyte is roughly ==three parts water to one part sulphuric acid== (specific gravity about 1.2–1.28).\n• Always add acid to water, never water to acid.", sec=S)
P("The storage battery generally used in an electric power station is the",
  ["Nickel–Cadmium battery", "Zinc–Carbon battery", "Lead–Acid battery", "Lithium–ion battery"], 2,
  "Substations and power stations use ==lead–acid batteries== (cheap, high surge current, reliable) for DC control, tripping and emergency supply.\n• Ni–Cd: long life, used where low maintenance is needed; zinc–carbon is a primary (non-rechargeable) cell.", sec=S)
P("The output voltage V_{o} of a boost converter is related to the duty cycle D as",
  ["V_{o} = V_{in}/(1 − D)", "V_{o} = V_{in}/(1 − D)^{2}", "V_{o} = V_{in}/(1 + D)", "V_{o} = V_{in}/(1 + D)^{2}"], 0,
  "Boost: ==V_{o} = V_{in}/(1 − D)== (always ≥ V_{in}).\n• Buck: V_{o} = DV_{in}; buck–boost: V_{o} = −DV_{in}/(1 − D).", sec=S)
P("A device consuming 15 W is switched on for 6 hours a day and another device consuming 20 W is operated for 3 hours a day. The minimum Ah rating of a 12 V battery supplying power to the devices is",
  ["12.5 Ah", "35 Ah", "15 Ah", "20 Ah"], 0,
  "Daily energy = 15 × 6 + 20 × 3 = 150 Wh → Ah = 150/12 = ==12.5 Ah== (minimum, before allowing for DOD and efficiency).\n• Practical size = Ah needed × days of autonomy/(DOD × efficiency).", sec=S)

S = EC
P("A capacitor stores energy in the",
  ["magnetic field", "electric field", "electromagnetic field", "rotating magnetic field"], 1,
  "A capacitor stores energy in the ==electric field== between its plates: W = ½CV^{2}.\n• An inductor stores energy in the magnetic field: W = ½LI^{2}.", sec=S)
P("A circuit whose properties are not the same in either direction is called a",
  ["Bilateral circuit", "Unilateral circuit", "Reversible circuit", "Inverted circuit"], 1,
  "If the behaviour changes with the direction of current, it is ==unilateral== (e.g. diode, transistor circuits).\n• Bilateral: R, L, C — same in both directions.", sec=S)
P("Find the value of R_{L} for which maximum power is transferred in the circuit shown.",
  ["2 Ω", "5 Ω", "31 Ω", "9 Ω"], 3,
  "R_{th}: short the 12 V source and open the 2 A source. 6 Ω ∥ 12 Ω = 4 Ω, then + 3 Ω = 7 Ω, then + 2 Ω = 9 Ω.\nMaximum power when R_{L} = R_{th} = ==9 Ω==.\n• P_{max} = V_{th}^{2}/(4R_{th}).", fig=(20, 192, 392, 598, 492), sec=S)
P("If a two port network is passive, then with the usual notation which of the following relationships is true?",
  ["h_{12} = h_{21}", "h_{12} = −h_{21}", "h_{11} = h_{22}", "h_{11}h_{22} − h_{12}h_{21} = 1"], 1,
  "A passive (linear, bilateral) network is reciprocal, and in h-parameters reciprocity is ==h_{12} = −h_{21}==.\n• Symmetry in h-parameters: Δh = h_{11}h_{22} − h_{12}h_{21} = 1.\n• Reciprocity: Z_{12} = Z_{21}, Y_{12} = Y_{21}, AD − BC = 1.", sec=S)
P("A circuit contains linear resistors and ideal voltage sources. If the values of all resistors are doubled, then the voltage across each resistor is",
  ["Halved", "Doubled", "Increased by four times", "Not changed"], 3,
  "All currents halve, but each voltage = (I/2)(2R) = IR → ==not changed== (voltage division depends only on resistance ratios).\n• With only current sources, all voltages would double instead.", sec=S)
P("The Thevenin equivalent circuit to the left of AB has R_{eq} given by",
  ["1/3", "1/2", "1", "3/2"], 1,
  "Kill the sources: the current source becomes an open circuit (so the 1 Ω in series with it carries nothing), and the voltage source becomes a short.\nLooking in from AB: the 1 Ω across AB is in parallel with the middle 1 Ω (through the shorted voltage source) → R_{eq} = 1 ∥ 1 = ==1/2 Ω==.", fig=(21, 250, 108, 505, 222), sec=S)
P("The voltage across the last resistor is V. All the resistors are unity. Then V_{s} is given by",
  ["13 V", "8 V", "4 V", "10 V"], 0,
  "Work backwards from the end (take V = 1 V): last branch current = 1 A; voltage at the 2nd node = 1 + 1 = 2 V; current in its shunt 1 Ω = 2 A → series current = 3 A.\nVoltage at the 1st node = 2 + 3 = 5 V; shunt current 5 A → first series current = 8 A.\nV_{s} = 5 + 8 = ==13 V== (i.e. V_{s} = 13V).\n• Ladder networks: start at the far end and walk back to the source.", fig=(21, 198, 385, 550, 500), sec=S)
P("In the circuit shown, the current I is given by (1 A current source, a 2 Ω resistor in series with a 2 V battery, and an 8 V battery, all between node a and the bottom node)",
  ["−2 A", "2 A", "3 A", "4 A"], 1,
  "The 8 V battery fixes node a at V_{a} = 8 V (long plate = positive, at the top in both batteries).\nCurrent down through 2 Ω and the 2 V battery = (8 − 2)/2 = 3 A.\nKCL at a: 1 A (source) + I (up through the 8 V battery) = 3 A → I = ==2 A==.\n• An ideal voltage source in parallel fixes the node voltage; its own current is found last, from KCL.", fig=(21, 310, 645, 550, 790), sec=S)
P("All ______ are loops but all ______ are not meshes.",
  ["Loops, Meshes", "Meshes, Loops", "Branches, Loops", "Nodes, Branches"], 1,
  "A mesh is a loop that contains no other loop inside it. So all ==meshes are loops, but all loops are not meshes==.\n• Number of independent meshes = b − n + 1.", sec=S)
P("The susceptance offered by an impedance with R and X is given by",
  ["R/(R^{2} + X^{2})", "−R/(R^{2} + X^{2})", "X/(R^{2} + X^{2})", "−X/(R^{2} + X^{2})"], 3,
  "Y = 1/(R + jX) = (R − jX)/(R^{2} + X^{2}) = G + jB → B = ==−X/(R^{2} + X^{2})== and G = R/(R^{2} + X^{2}).\n• Inductive impedance (X > 0) gives negative susceptance.", sec=S)
P("Kirchhoff's current law is based on the",
  ["Law of conservation of energy", "Law of conservation of charges", "Faraday's law", "Ampere's circuital law"], 1,
  "Charge cannot pile up at a node: what flows in must flow out → KCL rests on ==conservation of charge==.\n• KVL rests on conservation of energy.", sec=S)

S = EMF
P("If A is the vector magnetic potential, then ∇ · A = ?",
  ["0", "1", "∞", "Constant"], 0,
  "For static fields the Coulomb gauge is chosen: ==∇·A = 0==. Then B = ∇ × A and ∇^{2}A = −μ_{0}J.\n• A = (μ_{0}/4π)∫ J dv/R.", sec=S)
P("The force between two long parallel conductors is inversely proportional to the",
  ["Radius of the conductor", "Current in one conductor", "Distance between the conductors", "Product of currents in two conductors"], 2,
  "F/l = μ_{0}I_{1}I_{2}/(2πd) → inversely proportional to the ==distance between the conductors== (directly to the product of currents).\n• Same direction currents attract; opposite directions repel.\n• This force defines the ampere (2 × 10^{−7} N/m at 1 m spacing).", sec=S)
P("A toroid has a core of cross sectional area 2500 mm^{2}, mean diameter 250 mm (printed as 250 × 10^{−6}) and μ_{r} = 1000. What is the number of turns to be wound on the core to obtain an inductance of 1 henry?",
  ["250", "1000", "500", "750"], 2,
  "Mean length l = πD = π × 0.25 = 0.785 m; A = 2.5 × 10^{−3} m^{2}.\nL = μ_{0}μ_{r}N^{2}A/l → N^{2} = 1 × 0.785/(4π × 10^{−7} × 1000 × 2.5 × 10^{−3}) = 2.5 × 10^{5} → N = ==500 turns==.", sec=S)
P("What is the electric field inside a perfect conductor?",
  ["Infinity", "Zero", "Uniform throughout the conductor", "Maximum compared to other parts"], 1,
  "Free charges move until they cancel any internal field, so E = ==0== inside a perfect conductor; all charge sits on the surface and the conductor is an equipotential.", sec=S)
P("Which one of the following is zero as applied to electromagnetic fields?",
  ["grad div A", "div grad A", "div curl A", "curl curl A"], 2,
  "Identity: ==∇·(∇ × A) = 0== for any vector field.\n• Also ∇ × (∇V) = 0.\n• div grad = ∇^{2} (Laplacian).", sec=S)
P("If the static magnetic flux density is B, then",
  ["∇ × B = 0", "∇ · B = 0", "∇ · B = J", "∇^{2}B = 0"], 1,
  "==∇·B = 0== (no magnetic monopoles).\n• ∇ × B = μ_{0}J (not zero where current flows).", sec=S)
P("The magnetic field required to reduce the residual magnetism to zero is called",
  ["Retentivity", "Coercivity", "Hysteresis", "Saturation magnetism"], 1,
  "==Coercivity== (coercive force H_{c}) is the reverse field needed to bring B back to zero.\n• Retentivity: B left when H is removed.\n• Permanent magnets: high coercivity; transformer cores: low coercivity (narrow loop).", sec=S)
P("Which one of the following statements is correct? On a conducting surface boundary, electric field lines are",
  ["Always tangential", "Always Normal", "Neither tangential nor normal", "At an angle depending on the field intensity"], 1,
  "A conductor's surface is an equipotential, so the tangential E is zero: field lines leave it ==always normal== to the surface (E_{n} = ρ_{s}/ε).", sec=S)
P("∇ · B = 0 is based on",
  ["Gauss's Law", "Lenz's Law", "Ampere's Law", "Continuity equation"], 0,
  "∇·B = 0 is ==Gauss's law for magnetism==: the net magnetic flux through any closed surface is zero.\n• Continuity equation: ∇·J = −∂ρ/∂t.", sec=S)
P("Point charges Q_{1} = 1 nC and Q_{2} = 2 nC are a distance apart. Which of the following statements is incorrect?",
  ["The force on Q_{1} is repulsive", "The force on Q_{2} is the same in magnitude as that on Q_{1}", "As the distance between them decreases, the force on Q_{1} increases linearly", "The force on Q_{2} is along the line joining them"], 2,
  "Coulomb's law F = Q_{1}Q_{2}/(4πεr^{2}) varies as 1/r^{2}, so the force increases as the inverse square, ==not linearly== → (C) is incorrect.\n• Like charges repel; forces are equal and opposite (Newton's third law) and along the joining line.", sec=S)

S = MI
P("The most commonly used wattmeter is the",
  ["Induction type", "Electro static type", "Electro dynamometer type", "Moving Iron type"], 2,
  "The ==electrodynamometer== wattmeter (fixed current coil, moving pressure coil) works on both AC and DC with good accuracy → most common.\n• Induction type: AC only (energy meters).", sec=S)
P("To measure voltage and current in a circuit, the voltmeter and ammeter are connected respectively in",
  ["Series and series", "Series and parallel", "Parallel and parallel", "Parallel and series"], 3,
  "Voltmeter ==in parallel==, ammeter ==in series== with the load.", sec=S)
P("Digital instruments have input impedance of the order of",
  ["Less than 100 Ω", "Greater than 100 Ω and less than 1 kΩ", "Greater than 1 kΩ", "Mega ohm"], 3,
  "Digital voltmeters have very high input impedance, typically ==10 MΩ or more==, so they hardly load the circuit.\n• Analog PMMC voltmeter: sensitivity × range (e.g. 20 kΩ/V).", sec=S)
P("Which one of the following is a passive transducer?",
  ["Piezo electric", "Thermo couple", "Photovoltaic cell", "LVDT"], 3,
  "A passive transducer needs external excitation: the ==LVDT== needs an AC supply to its primary.\n• Active (self-generating): piezoelectric, thermocouple, photovoltaic cell, tachogenerator.", sec=S)
P("For a monotonic D/A converter, the error allowed is less than",
  ["1 LSB", "+1/2 LSB", "−1/2 LSB", "2 LSB"], 1,
  "A DAC is guaranteed monotonic (output never decreases for increasing input) if its differential non-linearity stays within ==±½ LSB==.\n• Resolution of an n-bit DAC = V_{FS}/(2^{n} − 1).", sec=S)
P("Statement I: The dual slope ADC is the most preferred digital conversion approach (in digital voltmeters).\nStatement II: It provides high accuracy and suppresses the hum (noise) effect.",
  ["Statements I and II are true. Statement II is the correct explanation of I.", "Statements I and II are true. II is not the correct explanation of I.", "Statement I is true and II is false.", "Statement II is true and statement I is false."], 0,
  "The dual-slope ADC integrates the input, so noise and 50 Hz hum average out, and its accuracy does not depend on R and C values → ==both true, and II explains I==.\n• Drawback: slow conversion.\n• Fastest ADC: flash (parallel) type; SAR: medium speed.", sec=S)
P("Which one of the following gives the gauge factor of a strain gauge?",
  ["(ΔL/L)/(ΔR/R)", "(ΔR/R)/(ΔL/L)", "(ΔR/R)/(ΔD/D)", "(ΔR/R)/(Δe/e)"], 1,
  "Gauge factor G = ==(ΔR/R)/(ΔL/L)== = 1 + 2ν + (Δρ/ρ)/ε.\n• Metal gauges: G ≈ 2; semiconductor gauges: G ≈ 100–150 (but temperature sensitive).", sec=S)
P("The deflection sensitivity of a CRT is 0.01 mm/V. Calculate the shift produced in the spot when 400 V is applied to the vertical plates.",
  ["0.4 mm", "4 mm", "4 cm", "0.04 mm"], 1,
  "Shift = sensitivity × voltage = 0.01 × 400 = ==4 mm==.\n• Deflection sensitivity S = L l/(2 d V_{a}) m/V — it falls as the anode voltage rises.", sec=S)
P("The sensitivity of a voltmeter is given by",
  ["Ω/V", "V/Ω", "I/Ω", "Ω/I"], 0,
  "Voltmeter sensitivity = 1/I_{fsd} in ==ohms per volt== (e.g. 20 kΩ/V). Higher Ω/V means less loading.", sec=S)

S = CS
P("The addition of zeros in a transfer function causes",
  ["lead compensation", "lag compensation", "lead-lag compensation", "Zero compensation"], 0,
  "A zero adds positive phase (it pulls the root locus to the left), improving stability and speed of response → ==lead compensation==.\n• Adding poles gives lag action (better steady-state accuracy, slower response).", sec=S)
P("Which of the following is an open loop control system?",
  ["Field controlled DC motor", "Ward leonard control", "Metadyne", "Stroboscope"], 0,
  "A ==field-controlled DC motor== without speed feedback is an open-loop system: the field current is set and the speed is not measured.\n• Metadyne and amplidyne are feedback (rotating amplifier) systems; the stroboscope is a speed-measuring instrument.", sec=S)
P("A car is running at a constant speed of 50 km/h. Which of the following is the feedback element for the driver?",
  ["Clutch", "Eyes", "Needle of the speedometer", "Steering wheel"], 2,
  "The driver reads the speed from the ==needle of the speedometer== — that is the feedback (measuring) element. The driver acts as controller; the eyes are the sensing organ.", sec=S)
P("______ technique is not applicable to non-linear systems.",
  ["Nyquist criterion", "Quasi Linearization", "Functional analysis", "Phase-Plane representation"], 0,
  "The ==Nyquist criterion== (like Bode, root locus and transfer functions) applies only to linear time-invariant systems.\n• Non-linear methods: phase plane, describing function, Lyapunov, quasi-linearisation, functional analysis.", sec=S)
P("The transfer function of the parallel L–R–C circuit shown (current source input i, output voltage across C), with zero initial conditions, is",
  ["(1/s)(I(s)/C) = E_{0}(s)", "(1/I(s))(s/C) = E_{0}(s)", "(C/s) I(s) = E_{0}(s)", "0"], 0,
  "For the capacitor branch, i_{C} = C de_{0}/dt → E_{0}(s) = I_{C}(s)/(sC), which is option ==(A) (1/s)(I(s)/C) = E_{0}(s)== — the key for this question.\nFor the complete parallel circuit the source current divides among L, R and C: E_{0}(s) = I(s)/(1/sL + 1/R + sC) = I(s) × sL/(s^{2}LC + sL/R + 1).\n• Parallel RLC is the dual of series RLC (current ↔ voltage, C ↔ L, G ↔ R).", fig=(26, 245, 112, 555, 212), sec=S)
P("The loop gain of a closed loop system is given by K/[s(s + 2)(s + 4)]. The value of K for which the system just becomes unstable is",
  ["K = 6", "K = 8", "K = 48", "K = 96"], 2,
  "Characteristic equation: s^{3} + 6s^{2} + 8s + K = 0. Routh s^{1} row: (48 − K)/6 = 0 → K = ==48== (oscillation at ω = √8 = 2.83 rad/s).\n• Shortcut for s^{3} + as^{2} + bs + c: marginal when ab = c.", sec=S)
P("The Nyquist plot of the loop transfer function G(s)H(s) of a closed loop system passes through the (−1, j0) point in the G(s)H(s) plane. The phase margin of the system is",
  ["0°", "45°", "90°", "180°"], 0,
  "At −1 + j0 the gain is 1 and the phase is −180° at the same frequency → PM = 180° + ∠GH = ==0°== (and GM = 0 dB): marginally stable.\n• PM = 180° + ∠G(jω_{gc}); GM = 1/|G(jω_{pc})|.", sec=S)
P("In a closed loop control system, which of the following signals runs the plant?",
  ["Reference", "Error", "Actuating", "Feedback"], 2,
  "The ==actuating signal== (the controller output acting on the plant) drives the plant. The error (reference − feedback) is processed by the controller to produce it.", sec=S)
P("A polynomial equation F(s) = s^{5} − 3s^{4} + 5s^{3} − 7s^{2} + 4s + 20 = 0 is given. F(s) = 0 has",
  ["A single complex root with remaining roots real", "One positive real root and four complex roots with positive real part", "One negative root, two imaginary roots and (two) roots with positive real part", "One positive real root, two imaginary roots and two roots with negative real part"], 2,
  "The roots are s = −1, s = ±j2 and s = 2 ± j1 (check: (s + 1)(s^{2} + 4)(s^{2} − 4s + 5) = F(s)).\nSo there is ==one negative real root, two purely imaginary roots and two roots with positive real part== — option (C), worded loosely in the booklet.\n• Routh: a row of zeros (auxiliary equation s^{2} + 4) shows the jω-axis roots; sign changes show the right-half-plane roots.", sec=S)
P("The system shown in the figure has gain 2. Then the value of K is",
  ["2", "1/2", "1", "K can have any value"], 3,
  "Let x = KG·r (output of the KG block). First summer: e_{1} = R − x/G = R − K r. Second summer: e_{2} = G e_{1} + x = G R − GK r + KG r = G R.\nOutput r = (2/G) e_{2} = 2R → gain = 2 for every K → ==K can have any value== (the two K paths cancel).", fig=(27, 155, 105, 615, 205), sec=S)
P("A transfer function can be obtained from",
  ["Signal flow graph", "Analogous table", "Output–input ratio", "Zeros"], 0,
  "Using Mason's gain formula on a ==signal flow graph== (or block-diagram reduction) gives the transfer function: T = Σ P_{k}Δ_{k}/Δ.\n• Δ = 1 − (sum of loop gains) + (sum of products of non-touching pairs) − …", sec=S)

S = EM
P("A synchronous machine has higher capacity for",
  ["Leading p.f.", "Lagging p.f.", "It doesn't depend upon the p.f. of the machine", "It depends upon the p.f. of the load"], 0,
  "At leading p.f. (motor over-excited) the excitation emf E is high, so the maximum power EV/X_{s} that it can handle is higher → ==leading power factor==.\n• An over-excited synchronous motor running at no load is a synchronous condenser (supplies reactive power).", sec=S)
P("In an alternator, if m is the number of slots per pole per phase and v is the slot pitch angle, then the breadth (distribution) factor of the armature winding is",
  ["sin(v/2)/[m sin(mv/2)]", "sin(mv/2)/[m sin(v/2)]", "m sin(v/2)/sin(mv/2)", "sin(mv/2)/sin(v/2)"], 1,
  "==K_{d} = sin(mβ/2)/[m sin(β/2)]== (β = slot angle) — always ≤ 1.\n• Pitch factor K_{p} = cos(α/2), α = short-pitch angle.\n• E_{ph} = 4.44 f Φ T K_{p} K_{d}.", sec=S)
P("In a synchronous motor, the magnitude of the stator back emf E_{b} depends on",
  ["Speed of the motor", "Load on the motor", "Both the speed and rotor flux", "d.c. excitation only"], 3,
  "E_{b} ∝ ΦN, and N is fixed at synchronous speed, so E_{b} depends on the flux, i.e. ==the d.c. excitation only==. Load changes only the load angle δ.\n• Under-excited → lagging p.f.; over-excited → leading p.f. (V-curves).", sec=S)
P("Match the motor with its typical application:\n1. Permanent magnet dc motor 2. Stepper motor 3. Single phase induction motor 4. Universal motor\nP. Cassette tape recorder Q. Ceiling fan R. Hand drills S. Digital control system",
  ["1-S 2-P 3-R 4-Q", "1-P 2-S 3-Q 4-R", "1-Q 2-R 3-P 4-S", "1-Q 2-P 3-S 4-R"], 1,
  "PMDC → tape recorders, toys (P); stepper → digital control/printers/CNC (S); single-phase induction (capacitor) motor → ceiling fan (Q); universal motor → hand drills, mixers (R).\nAnswer: ==1-P 2-S 3-Q 4-R==\n• Universal motor: series motor that runs on AC and DC, very high speed.", sec=S)
P("The saving in copper achieved by converting a 2-winding transformer into an autotransformer is determined by the",
  ["Voltage transformation ratio", "Load on the secondary", "Magnetic quality of core material", "Size of the transformer core"], 0,
  "Copper in auto = (1 − K) × copper in a two-winding transformer, so the saving = K × (two-winding copper), set by the ==voltage transformation ratio== K = V_{2}/V_{1} (largest when K is near 1).", sec=S)
P("If the iron core of a transformer is replaced by an air core, then the hysteresis losses in the transformer will",
  ["Increase", "Decrease", "Remain unchanged", "Become zero"], 3,
  "Hysteresis loss occurs only in magnetic material (P_{h} = ηB_{m}^{1.6}fV). Air has no hysteresis loop, so the loss ==becomes zero== (but the magnetising current becomes very large).", sec=S)
P("A transformer rated at 2000 kVA, 250 Hz is operated at 50 Hz. Its kVA rating should be revised to",
  ["400 kVA", "20,000 kVA", "No change in kVA", "10,000 kVA"], 0,
  "To keep the flux (V/f) the same, the voltage must fall in proportion to f: V' = V × 50/250. The current rating (copper heating) stays the same, so kVA' = 2000 × 50/250 = ==400 kVA==.", sec=S)
P("A single phase, 10 kVA, 2000/200 V, 50 Hz transformer is connected to form an autotransformer as shown in the figure. What are the values of V_{1} and I_{2} respectively?",
  ["2200 V, 55 A", "2200 V, 45 A", "2000 V, 45 A", "1800 V, 45 A"], 3,
  "The 200 V winding carries its rated 50 A (10 kVA/200 V). The dots are at the junction ends of the two coils, so the 200 V winding opposes the 2000 V winding: V_{1} = 2000 − 200 = 1800 V.\nPower balance: 1800 × 50 = 90 kVA = 2000 × I_{2} → I_{2} = 45 A → ==1800 V, 45 A==.\n• Additive polarity would give 2200 V and 55 A.", fig=(28, 270, 428, 580, 645), sec=S)
P("The primary reason for making the coil span of a d.c. armature winding equal to a pole pitch is to",
  ["obtain a coil span of 180° (electrical)", "ensure the addition of e.m.f.s of consecutive turns", "distribute the winding uniformly under different poles", "obtain a full-pitch winding"], 1,
  "With a full-pitch coil, its two sides are always under opposite poles, so the emfs in them ==add up== (maximum emf per coil).\n• DC machine windings are usually nearly full-pitch; alternator windings are often short-pitched to cut harmonics.", sec=S)
P("The location of the interpoles in a DC machine is",
  ["on the main poles", "closer to the main poles", "at the right hand side of main poles", "midway between the main poles"], 3,
  "Interpoles (commutating poles) sit ==midway between the main poles==, on the geometric neutral axis, with their winding in series with the armature.\n• Generator: interpole has the polarity of the next main pole ahead; motor: of the main pole just behind.", sec=S)

S = PS
P("Which of the following is correct?",
  ["For 110 kV and above, vacuum circuit breakers are not used", "There is no fire hazard in minimum oil circuit breakers", "Air circuit breakers proved to be better than SF_{6} circuit breakers in 11 kV to 33 kV applications", "Pure SF_{6} is toxic"], 0,
  "Vacuum breakers are used mainly up to 33 kV (one interrupter's voltage limit), so ==for 110 kV and above they are not used== (SF_{6} is used).\n• Minimum oil CBs still have some fire risk; pure SF_{6} is non-toxic (its arc products are toxic); SF_{6} beats air for 11–33 kV.", sec=S)
P("For a single phase two wire system compared to a two wire dc system, the copper efficiency, defined as the ratio of ac to dc conductor cross-section under the same maximum potential between conductor and earth, is",
  ["2/cos^{2}φ", "cos^{2}φ/2", "1/cos^{2}φ", "2.67/cos^{2}φ"], 0,
  "With the same peak voltage to earth, the AC rms voltage is 1/√2 of DC, so AC current is √2/cos φ times larger; for equal losses the copper needed is ==2/cos^{2}φ== times that of the 2-wire DC system.\n• 3-φ 3-wire AC: 0.5/cos^{2}φ; 3-φ 4-wire: 0.583/cos^{2}φ.", sec=S)
P("The sag produced in the conductor of a transmission line depends on",
  ["weight of the conductor only", "tension in the conductor only", "length of the conductor only", "length, weight and tension of the conductor"], 3,
  "Sag S = wl^{2}/(8T) (for span l), so it depends on the ==span length, conductor weight (with ice/wind) and tension==, and also on temperature.\n• Supports at unequal heights: x_{1} = l/2 − Th/(wl).", sec=S)
P("In a short line, for zero regulation",
  ["R cos φ_{r} = X sin φ_{r}", "R sin φ_{r} = X cos φ_{r}", "2R = X", "R = 2X"], 0,
  "Regulation ≈ (IR cos φ − IX sin φ)/V at leading p.f. It is zero when ==R cos φ_{r} = X sin φ_{r}==, i.e. tan φ_{r} = R/X (leading).", sec=S)
P("The rate of rise of restriking voltage (RRRV) is given by the expression",
  ["ω_{n}E sin ω_{n}t", "ω_{n}E cos ω_{n}t", "E sin ω_{n}t", "E cos ω_{n}t"], 0,
  "Restriking voltage v = E(1 − cos ω_{n}t), ω_{n} = 1/√(LC). Its rate of rise dv/dt = ==ω_{n}E sin ω_{n}t== (maximum ω_{n}E at t = π/2ω_{n}).\n• Peak restriking voltage = 2E.\n• Resistance switching reduces RRRV.", sec=S)
P("The negative sequence reactance of a synchronous machine is given by",
  ["j(X_{d}′ + X_{q}′)/2", "j(X_{d}″ + X_{q}″)/2", "j(X_{d}′ − X_{q}′)/2", "j(X_{d}″ − X_{q}″)/2"], 1,
  "The negative-sequence field rotates at twice synchronous speed relative to the rotor, so the rotor acts like a damper winding: ==X_{2} ≈ (X_{d}″ + X_{q}″)/2==.\n• Typical order: X_{d} > X_{d}′ > X_{d}″ ≈ X_{2} > X_{0}.", sec=S)
P("A load flow study is carried out for",
  ["Fault calculations", "Stability studies", "System planning", "Load frequency control"], 2,
  "Load flow gives bus voltages, line flows and losses in the normal steady state — used for ==system planning==, operation and future expansion.\n• Methods: Gauss–Seidel, Newton–Raphson (fast convergence), fast decoupled.\n• Bus types: slack, PV (generator), PQ (load).", sec=S)
P("When there is a change in load in a power station having a number of generating units operating in parallel, the system frequency is controlled by",
  ["adjusting the steam input to the units", "adjusting the field excitation of the generators", "changing the load divisions between the units", "injecting reactive power at the station bus-bar"], 0,
  "Frequency follows the balance of real power, which is set by the prime mover → ==adjusting the steam (turbine) input== through the governors.\n• Field excitation controls voltage and reactive power (Q–V).", sec=S)
P("As the load factor of a generating plant increases, the generation cost per unit of energy generated",
  ["decreases", "increases", "may increase or decrease", "remains the same"], 0,
  "A higher load factor spreads the fixed (capital) charges over more units, so the cost per kWh ==decreases==.\n• Load factor = average load/maximum demand.", sec=S)
P("Ring main distribution is preferred to a radial system because",
  ["Voltage drop in the feeder is less and supply is more reliable", "Voltage drop in the feeder is less and power factor is high", "Power factor is high and supply is more reliable", "Power factor is high and system is less expensive"], 0,
  "In a ring main each consumer is fed from two sides, so the ==voltage drop is less and the supply is more reliable== (a fault section can be isolated).\n• Radial: simple and cheap, but a fault cuts off all consumers beyond it.", sec=S)

S = AD
P("Which of the following flip-flops does not have the race problem?",
  ["T flip-flop", "D flip-flop", "J-K flip-flop", "Master–Slave flip-flop"], 3,
  "The race-around problem occurs in a level-triggered JK flip-flop with J = K = 1 when the clock pulse is longer than the propagation delay. The ==master–slave== arrangement (or edge triggering) removes it.", sec=S)
P("The two input signals for an AND gate are x = 01100 and y = 00110. The output signal is",
  ["0 0 1 0 0", "0 1 0 1 1", "0 1 1 1 0", "1 0 0 0 1"], 0,
  "Bit by bit AND: 0·0, 1·0, 1·1, 0·1, 0·0 → ==0 0 1 0 0== (high only in the third interval).\n• OR would give 01110; XOR 01010.", sec=S)
P("Convert decimal 41 to binary",
  ["101001", "110110", "001001", "100101"], 0,
  "41 = 32 + 8 + 1 → ==101001==.\n• Check: 41 ÷ 2 gives remainders 1, 0, 0, 1, 0, 1 (read upward).", sec=S)
P("The primary function of a filter used in the rectifier output is to",
  ["minimise a.c. input variations", "suppress odd harmonics in the rectifier output", "stabilise the d.c. level of the output voltage", "remove ripples from the rectified output"], 3,
  "The filter (capacitor, choke, LC, π) ==removes the ripple== (AC part) and passes the DC part. Voltage stabilisation is the job of a regulator (Zener, IC).\n• Capacitor filter ripple factor = 1/(4√3 fCR) for a full-wave rectifier.", sec=S)
P("A power supply has no-load and full-load voltages of 30 V and 25 V respectively. The percentage voltage regulation is",
  ["5%", "10%", "20%", "40%"], 2,
  "% regulation = (V_{NL} − V_{FL})/V_{FL} × 100 = 5/25 × 100 = ==20 %==.\n• An ideal supply has 0 % regulation.", sec=S)
P("One of the conditions for oscillations is that the phase shift around the feedback loop must be effectively equal to",
  ["180°", "90°", "0°", "270°"], 2,
  "Barkhausen criterion: |Aβ| = 1 and total loop phase shift = ==0°== (or 360°).\n• RC phase-shift oscillator: amplifier 180° + RC network 180°.", sec=S)
P("In a monostable multivibrator using the 555 timer, R = 100 kΩ and the delay time T = 100 ms. Then the value of C is",
  ["1.99 μF", "0.9 μF", "1.19 μF", "1.95 μF"], 1,
  "T = 1.1RC → C = 0.1/(1.1 × 10^{5}) = 0.909 μF ≈ ==0.9 μF==.\n• Astable: t_{H} = 0.693(R_{A} + R_{B})C, t_{L} = 0.693R_{B}C.", sec=S)
P("A circuit which has n input signals and one output signal is known as a",
  ["Multiplexer", "De-multiplexer", "Adder", "Decoder"], 0,
  "A ==multiplexer== (data selector) routes one of many inputs to a single output, chosen by select lines (2^{m} inputs need m select lines).\n• DEMUX: one input → many outputs.", sec=S)
P("The number of flip-flops required in a modulus-10 Johnson counter and a modulus-10 ring counter are respectively",
  ["10, 10", "5, 5", "5, 10", "10, 5"], 2,
  "Johnson (twisted ring) counter: mod = 2n → n = 5. Ring counter: mod = n → n = 10. Answer ==5, 10==.\n• Ripple binary counter: mod 2^{n}.", sec=S)
P("Given that the op-amp is ideal, the output voltage V_{o} is (R from the inverting input to ground, 2R feedback, +2 V at the non-inverting input, supply ±10 V)",
  ["4 V", "6 V", "7.5 V", "12.12 V"], 1,
  "Non-inverting amplifier: V_{o} = (1 + R_{f}/R_{1})V_{in} = (1 + 2R/R) × 2 = ==6 V== (within the ±10 V supply, so no saturation).", fig=(31, 165, 762, 560, 918), sec=S)
P("The number of diodes required in a bridge rectifier circuit is",
  ["one", "two", "three", "four"], 3,
  "A bridge rectifier uses ==four diodes==, two conducting in each half cycle. No centre-tapped transformer is needed; PIV per diode = V_{m}.\n• Centre-tap full wave: 2 diodes, PIV = 2V_{m}.", sec=S)

S = PE
P("For a single phase pulse controlled rectifier with input voltage 400 sin 314t, a counter EMF and resistive load of 200 V, the possible range of firing angle would be",
  ["30° to 90°", "30° to 180°", "60° to 120°", "30° to 150°"], 3,
  "The SCR can conduct only while v_{s} > E: sin θ_{1} = 200/400 → θ_{1} = 30°, and conduction must start before θ_{2} = 180° − 30° = 150°.\nRange: ==30° to 150°==.", sec=S)
P("A single phase half controlled rectifier is driving a separately excited DC motor. The back emf constant is 0.5 V/rpm. The armature current is 5 A. The armature resistance is 2 Ω. The converter is working from a 230 V AC supply with a firing angle of 30°. The speed of the motor will be",
  ["339 rpm", "359 rpm", "366 rpm", "386 rpm"], 2,
  "V_{dc} = (V_{m}/π)(1 + cos α) = (325.3/π)(1 + 0.866) = 193.2 V.\nE_{b} = 193.2 − 5 × 2 = 183.2 V → N = 183.2/0.5 = ==366 rpm==.\n(The answer key marked on the booklet shows 386 rpm, but the working gives 366 rpm.)\n• Fully controlled: V_{dc} = (2V_{m}/π) cos α.", sec=S)
P("In a single pulse modulated PWM inverter, the third harmonic can be eliminated if the pulse width is equal to",
  ["30°", "60°", "120°", "180°"], 2,
  "For a pulse of width 2d, the nth harmonic ∝ sin(nd). It vanishes when 3d = 180° → d = 60° → pulse width 2d = ==120°==.\n• To remove the nth harmonic: pulse width = 360°/n.", sec=S)
P("An SCR is a",
  ["Three layer three terminal device", "Three layer four terminal device", "Four layer three terminal device", "Two layer two terminal device"], 2,
  "SCR: PNPN — ==four layers, three junctions, three terminals== (anode, cathode, gate).\n• TRIAC: bidirectional; DIAC: no gate.", sec=S)
P("Maximum string efficiency is achieved when",
  ["uniform distribution of voltage across SCRs in the string appears", "uneven voltage distribution across SCRs in a string appears", "one of the SCRs shares maximum voltage and the rest share the same voltage", "the first and last SCRs in the string share the maximum voltage and the remaining SCRs share the same voltage"], 0,
  "String efficiency = string rating/(n × single SCR rating). It is 100 % only when every SCR shares ==the voltage (and current) uniformly==.\n• Static equalising: shunt resistors; dynamic: RC snubbers.\n• Derating factor = 1 − string efficiency.", sec=S)
P("V = input voltage, V_{o} = output voltage, D = duty cycle, a = transformer ratio. Match the SMPS topology with its output voltage:\n(a) Boost (b) Buck (c) Buck-Boost (d) Isolated Buck-Boost\n1. V_{o} = VD 2. V_{o} = −VD/(1 − D) 3. V_{o} = VD/(1 − D) 4. V_{o} = VD/[a(1 − D)]",
  ["2 1 3 4", "3 1 2 4", "2 4 3 1", "3 4 2 1"], 1,
  "Buck → V_{o} = VD (1); buck–boost → −VD/(1 − D) (2); isolated buck–boost (flyback) → VD/[a(1 − D)] (4); the remaining entry 3 goes to boost.\nAnswer: ==a-3, b-1, c-2, d-4==.\n• Note: the exact boost relation is V_{o} = V/(1 − D); list entry 3 is printed with an extra D.", sec=S)
P("The latching current in the given circuit is 4 mA (printed as 4 ms). The minimum width of the gate pulse required to turn on the thyristor is",
  ["6 μs", "4 μs", "2 μs", "1 μs"], 1,
  "With an L load the current rises as i = (V/L)t = (100/0.1)t = 1000t A.\nThe gate must stay on until i reaches I_{L}: t = 4 × 10^{−3}/1000 = ==4 μs==.\n• Latching current > holding current (typically 2–3 times).", fig=(33, 268, 460, 525, 555), sec=S)
P("It is required to control the speed and braking operation of a DC shunt motor in both directions of rotation. The most suitable power electronic circuit will be",
  ["a half controlled converter", "a fully controlled converter", "a diode bridge converter", "a dual converter"], 3,
  "Four-quadrant operation (motoring and braking in both directions) needs reversible current and voltage → a ==dual converter== (two full converters back to back).\n• Full converter: quadrants I and IV; semi converter: quadrant I only.", sec=S)
P("The number of switches (thyristors) in a 3φ cycloconverter (3-phase to 3-phase, 3-pulse) is",
  ["3", "6", "12", "18"], 3,
  "Each output phase needs a positive and a negative 3-pulse group (3 + 3 = 6 SCRs), so 3 phases need ==18 SCRs==.\n• A 6-pulse (bridge) 3φ–3φ cycloconverter needs 36 SCRs.\n• Output frequency is lower than the input frequency (step-down).", sec=S)
P("For a type of chopper, V_{s}, R, I_{o} and α are the DC source voltage, load resistance, constant load current and duty cycle respectively. For this chopper, the average and RMS values of the free wheeling diode currents are",
  ["αI_{o}, √α I_{o}", "(1 − α)I_{o}, √(1 − α) I_{o}", "αV_{s}/R, √α V_{s}/R", "(1 − α)I_{o}, √α I_{o}"], 1,
  "The freewheeling diode carries I_{o} during the OFF time (1 − α)T: I_{avg} = ==(1 − α)I_{o}==, I_{rms} = ==√(1 − α) I_{o}==.\n• The switch carries αI_{o} (average) and √α I_{o} (rms).", sec=S)

S = DP
P("In the LOOP instruction of the 8086, the following operation is performed",
  ["jump on not overflow", "decrement CX and jump if CX ≠ 0", "decrement CX and jump if CX ≠ 0 and if ZF flag is set", "decrement CX and jump if CX ≠ 0 and if ZF flag is cleared"], 1,
  "LOOP: CX ← CX − 1; jump if ==CX ≠ 0==.\n• LOOPE/LOOPZ: also needs ZF = 1; LOOPNE/LOOPNZ: needs ZF = 0.\n• JCXZ: jump if CX = 0.", sec=S)
P("Why are RISC processors preferred more than CISC processors?",
  ["No. of pins in the chip is less", "No. of address and data lines are more", "Execution of one or more instructions per cycle", "Processing is register intensive"], 2,
  "RISC uses simple, fixed-length instructions and pipelining, so it ==completes about one instruction per clock cycle== (superscalar: more than one).\n• RISC: load/store architecture, many registers, hard-wired control.\n• CISC: complex variable-length instructions, microprogrammed control.", sec=S)
P("With a control word of 2AH and an input clock of 1 MHz (8253 timer), the approximate operating frequency is",
  ["1 Hz", "1 kHz", "10 kHz", "100 kHz"], 3,
  "2AH = 0010 1010: counter 0, load MSB only, mode 5 (hardware-triggered strobe), binary count.\nThe paper's key gives ==100 kHz==. The count value is not printed in the question, so take the key as given; with a count N the output frequency is f_{clk}/N (1 MHz/10 = 100 kHz).\n• Control word: SC1 SC0 | RW1 RW0 | M2 M1 M0 | BCD.", sec=S)
P("In the program status word (flag register) of the 8086, how many status flags and how many control flags are present?",
  ["3 and 6 respectively", "6 and 3 respectively", "9 and 6 respectively", "6 and 9 respectively"], 1,
  "==6 status flags== (CF, PF, AF, ZF, SF, OF) and ==3 control flags== (TF, IF, DF) → 9 active flags in a 16-bit register.\n• 8085 has 5 flags: S, Z, AC, P, CY.", sec=S)
P("The addressing mode of the 8085 instruction LDA 08A2H is",
  ["Direct addressing", "Register addressing", "Register indirect addressing", "Immediate addressing"], 0,
  "LDA addr loads A from the memory location whose 16-bit address is given in the instruction → ==direct addressing== (3-byte instruction).\n• MOV A, M: register indirect; MVI A, 32H: immediate; MOV A, B: register.", sec=S)
P("The window function for the Hamming window of a linear phase FIR filter is",
  ["w(n) = 1 for 0 ≤ n ≤ N; 0 else", "w(n) = 0.5 − 0.5 cos(2πn/N) for 0 ≤ n ≤ N; 0 else", "w(n) = 0.54 − 0.46 cos(2πn/N) for 0 ≤ n ≤ N; 0 else", "w(n) = 0.42 − 0.5 cos(2πn/N) + 0.08 cos(4πn/N) for 0 ≤ n ≤ N; 0 else"], 2,
  "Hamming: ==0.54 − 0.46 cos(2πn/N)==.\n• (A) rectangular; (B) Hanning; (D) Blackman.\n• Side-lobe level: rectangular −13 dB, Hanning −31 dB, Hamming −41 dB, Blackman −57 dB.", sec=S)
P("For the decoded sensor matrix mode of the 8279, the MMM (KKK) bits of the control word format 000DDMMM should be",
  ["001", "110", "101", "111"], 2,
  "Keyboard mode bits: 000 encoded scan 2-key lockout, 001 decoded scan 2-key lockout, 010/011 N-key rollover (encoded/decoded), 100 encoded sensor matrix, ==101 decoded sensor matrix==, 110/111 strobed input.\n• DD bits set the display mode (8/16 characters, left/right entry).", sec=S)
P("The control word 9BH sets the ports of the 8255 as follows",
  ["Port A as input in Mode 0, Port B as input in Mode 0", "Port A as input in Mode 0, Port B as input in Mode 1", "Port A as input in Mode 1, Port B as input in Mode 0", "Port A as input in Mode 1, Port B as input in Mode 1"], 0,
  "9BH = 1001 1011: D7 = 1 (I/O mode), D6D5 = 00 (group A mode 0), D4 = 1 (PA input), D3 = 1 (PC upper input), D2 = 0 (group B mode 0), D1 = 1 (PB input), D0 = 1 (PC lower input) → ==all ports input, mode 0==.\n• 80H: all ports output, mode 0.", sec=S)
P("The Intel 8257 chip is a",
  ["Programmable Timer", "Programmable keyboard/Display controller", "Programmable DMA Controller", "Serial Interface Controller"], 2,
  "8257: ==programmable DMA controller== (4 channels).\n• 8253/8254: timer; 8279: keyboard/display; 8251: USART (serial); 8255: PPI; 8259: interrupt controller.", sec=S)
P("The spacing between successive built-in vectored interrupts of the 8051 is",
  ["2 bytes", "4 bytes", "8 bytes", "16 bytes"], 2,
  "8051 vectors: INT0 0003H, Timer 0 000BH, INT1 0013H, Timer 1 001BH, Serial 0023H → spacing ==8 bytes==.\n• Reset vector: 0000H.", sec=S)
P("Which layer is divided into two sublayers, LLC and MAC?",
  ["Transport Layer", "Network Layer", "Data Link Layer", "Physical Layer"], 2,
  "IEEE 802 splits the ==data link layer== into logical link control (LLC) and medium access control (MAC).\n• OSI layers: physical, data link, network, transport, session, presentation, application.", sec=S)

S = RE
P("The fuel formed under the earth's surface by the decomposition of organic matter is called",
  ["Organic fuel", "Bio gas", "Fossil Fuel", "Under ground fuel"], 2,
  "Coal, oil and natural gas formed over millions of years from buried plants and animals are ==fossil fuels== (non-renewable).\n• Biogas is made quickly above ground by anaerobic digestion (≈ 55–65 % methane).", sec=S)
P("Steam reforming is currently the least expensive method of producing",
  ["Coal", "Bio gas", "Hydrogen", "Natural gas"], 2,
  "Steam methane reforming (CH_{4} + H_{2}O → CO + 3H_{2}, then the shift reaction) produces most of the world's ==hydrogen== at the lowest cost.\n• Electrolysis gives 'green' hydrogen when powered by renewables.", sec=S)
P("What is the Betz limit for a wind turbine?",
  ["5.93%", "59.3%", "60.9%", "55.5%"], 1,
  "Maximum power coefficient C_{p,max} = 16/27 = ==59.3 %==, reached when the downstream speed is one third of the upstream speed.\n• P = ½ρAV^{3}C_{p}: power ∝ V^{3} and ∝ D^{2}.", sec=S)
P("The minimum cut-in speed for a wind turbine blade is in the range",
  ["1.5 m/s to 2.5 m/s", "2.5 m/s to 5 m/s", "0.25 m/s to 1.5 m/s", "3 m/s to 6 m/s"], 1,
  "Turbines start producing power at a cut-in speed of about ==2.5–5 m/s==; rated speed ≈ 12–15 m/s; cut-out (shut-down) ≈ 25 m/s.", sec=S)
P("The most suitable generator for a large capacity wind power plant is the",
  ["Permanent magnet generator", "dc generator", "Induction generator", "Synchronous generator"], 2,
  "The ==induction generator== (especially the doubly-fed induction generator, DFIG) is rugged, cheap and tolerates speed changes, so it is widely used in large wind farms.\n• It draws reactive power from the grid (needs capacitors).", sec=S)
P("The Savonius rotor is associated with",
  ["Tidal energy", "Geothermal energy", "Wind turbine with vertical axis", "Wind energy with Horizontal axis"], 2,
  "The Savonius rotor is a drag-type ==vertical axis wind turbine== (S-shaped cups): high starting torque, low efficiency.\n• Darrieus: lift-type vertical axis (egg-beater) turbine, not self-starting.", sec=S)
P("The radiation in sunlight that gives us the feeling of hotness is",
  ["Visible radiation", "Infra Red radiation", "Red light", "Ultra violet radiation"], 1,
  "==Infrared radiation== (λ > 0.7 μm) carries heat.\n• Solar spectrum: about 7 % UV, 46 % visible, 47 % IR.", sec=S)
P("Shading of a solar module with all cells connected in series",
  ["Increases the power output and the module temperature", "Decreases the power output and the module temperature", "Decreases the power output and increases the module temperature", "Increases the power output and decreases the module temperature"], 2,
  "A shaded cell limits the string current and becomes reverse biased, absorbing power → ==power output falls and the shaded cell heats up== (hot spot).\n• Bypass diodes across groups of cells prevent this.", sec=S)
P("The reflectivity R is given by [(n_{1} − n_{2})/(n_{1} + n_{2})]^{2} when the angle of incidence, measured with respect to the perpendicular to the surface, is",
  ["0°", "30°", "45°", "60°"], 0,
  "This Fresnel formula is for ==normal incidence (0°)==.\n• For Si (n ≈ 3.9) in air, R ≈ 35 % — hence anti-reflection coatings (n_{ARC} = √(n_{1}n_{2})) and surface texturing.", sec=S)
P("The power density at the centre of the sun is estimated to be",
  ["100 W/m^{3}", "275 W/m^{3}", "525 kW/m^{2}", "1000 kW/m^{2}"], 1,
  "Fusion at the core releases only about ==275 W/m^{3}== — low per cubic metre, but the core is enormous.\n• The solar constant outside the atmosphere is about 1367 W/m^{2}; at the ground ≈ 1000 W/m^{2} (1 sun).", sec=S)
P("An increase in the temperature of solar cells causes",
  ["Net reduction in power and fill factor", "Net increase in power and fill factor", "Net reduction in power and increase in fill factor", "Net increase in power and decrease in fill factor"], 0,
  "Higher temperature lowers V_{oc} strongly (≈ −2.2 mV/°C per Si cell) and raises I_{sc} only slightly → ==power and fill factor both fall== (≈ −0.4 to −0.5 % power per °C).\n• FF = V_{mp}I_{mp}/(V_{oc}I_{sc}), typically 0.7–0.85.", sec=S)
P("The standard for testing PV modules made with the widely used crystalline-silicon solar cells is",
  ["EIC 12615", "ISO 61215", "IEC 61215", "EIC 21615"], 2,
  "==IEC 61215== covers design qualification of crystalline-silicon PV modules.\n• IEC 61646: thin-film modules; IEC 61730: module safety.\n• Standard test conditions (STC): 1000 W/m^{2}, 25 °C, AM 1.5.", sec=S)
