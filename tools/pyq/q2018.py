# TNPSC AE (Electrical) 2018 previous-year paper — questions transcribed from the original
# question booklet in the original order and option order. Answers worked out and verified.
# P(question, [A, B, C, D], answer_index, explanation, fig=(page, x0, y0, x1, y1))
#   fig box is in 800-px-wide page coordinates; cropped from the 300 dpi scan.
Q = []
def P(q, opts, a, e, fig=None, sec=None): Q.append(dict(q=q, o=opts, a=a, e=e, fig=fig, sec=sec))

S = "Electric Circuits"
P("The Y parameter matrix of the following network is [ 0  −1/2 ; 1/2  1 ]. The network is",
  ["Non reciprocal and active", "Non reciprocal and passive", "Reciprocal and active", "Reciprocal and passive"], 0,
  "Reciprocity needs y_{12} = y_{21}. Here y_{12} = −1/2 but y_{21} = +1/2, so the network is non-reciprocal. A non-reciprocal network must contain a dependent (controlled) source, so it is active → ==Non reciprocal and active==.\n• Reciprocal conditions: z_{12} = z_{21}, y_{12} = y_{21}, h_{12} = −h_{21}, AD − BC = 1.\n• Symmetric conditions: z_{11} = z_{22}, y_{11} = y_{22}, Δh = 1, A = D.", sec=S)
P("Two coupled inductors L_{1} = 0.2 H and L_{2} = 0.8 H have coefficient of coupling K = 0.7. The mutual inductance M is",
  ["0.2 H", "0.28 H", "0.112 H", "1 H"], 1,
  "M = K√(L_{1}L_{2}) = 0.7 × √(0.2 × 0.8) = 0.7 × 0.4 = ==0.28 H==.\n• 0 ≤ K ≤ 1; K = 1 means perfect (tight) coupling.\n• Series aiding: L = L_{1} + L_{2} + 2M; series opposing: L = L_{1} + L_{2} − 2M.", sec=S)
P("The Thevenin's equivalent circuit resistance R_{th} for the given network is",
  ["1 Ω", "2 Ω", "4 Ω", "Infinity"], 1,
  "Kill the sources: the 1 A current source becomes an open circuit and the 1 V source a short circuit.\nThe top 2 Ω is now in series with an open branch, so it carries no current. Only the vertical 2 Ω is seen between the terminals → R_{th} = ==2 Ω==.\n• Independent voltage source → short; independent current source → open.\n• Dependent sources are never killed; use a test source instead.", fig=(3, 95, 470, 340, 645), sec=S)
P("A parallel RLC circuit has R = 10000 Ω, L = 10 mH and C = 1 μF. The resonant frequency ω_{0} (rad/sec) and Q are respectively given by",
  ["10^{4} and 200", "10^{2} and 1", "10^{4} and 100", "10^{2} and 100"], 2,
  "ω_{0} = 1/√(LC) = 1/√(10 × 10^{−3} × 10^{−6}) = 1/10^{−4} = 10^{4} rad/s.\nParallel Q = ω_{0}RC = 10^{4} × 10^{4} × 10^{−6} = 100 → ==10^{4} and 100==.\n• Series RLC: Q = ω_{0}L/R = (1/R)√(L/C).\n• Parallel RLC: Q = R/(ω_{0}L) = ω_{0}RC = R√(C/L).", sec=S)
P("A balanced delta connected load has an impedance of 9∠30° Ω/phase. What is the impedance/phase of its equivalent star?",
  ["27∠30° Ω", "27∠90° Ω", "3∠30° Ω", "3∠20° Ω"], 2,
  "For a balanced load Z_{Y} = Z_{Δ}/3 = 9∠30°/3 = ==3∠30° Ω== (the angle does not change).\n• Z_{Δ} = 3Z_{Y}.\n• Same supply: power drawn in delta = 3 × power drawn in star.", sec=S)
P("In RLC parallel resonance the expression for quality factor is",
  ["1/ω_{0}RC", "ω_{0}L/R", "ω_{0}RC", "L/ω_{0}R"], 2,
  "For parallel resonance Q = R/(ω_{0}L) = ==ω_{0}RC==.\n• Parallel resonance: impedance is maximum (= R), line current is minimum → 'rejector' circuit.\n• Series resonance: impedance is minimum, current maximum → 'acceptor' circuit.", sec=S)
P("Calculate the power dissipation in the 3 Ω resistor",
  ["1.33 W", "5.33 W", "2.33 W", "4.33 W"], 1,
  "6 Ω ∥ 3 Ω = 2 Ω. Total R = 4 + 2 = 6 Ω → i = 12/6 = 2 A.\nVoltage across the parallel pair = 2 × 2 = 4 V.\nP_{3Ω} = V^{2}/R = 16/3 = ==5.33 W==.\n• In parallel, the smaller resistor takes the larger current and power.", fig=(4, 148, 345, 402, 470), sec=S)
P("Match List I (Network Theorems) with List II (Most distinguished property of network) and select the correct answer.\n(a) Reciprocity  (b) Tellegen's  (c) Superposition  (d) Maximum power transfer\n1. Impedance matching  2. Bilateral  3. Σ V_{k}i_{k} = 0  4. Linear  5. Non-linear",
  ["(a)3 (b)2 (c)4 (d)1", "(a)2 (b)3 (c)1 (d)4", "(a)1 (b)2 (c)3 (d)5", "(a)2 (b)3 (c)4 (d)1"], 3,
  "Reciprocity → needs a bilateral network (2). Tellegen → ΣV_{k}i_{k} = 0 (3). Superposition → linear networks (4). Maximum power transfer → impedance matching (1).\nAnswer: ==(a)2 (b)3 (c)4 (d)1==\n• Tellegen's theorem holds for any network (linear or non-linear, active or passive) — it depends only on KCL and KVL.", sec=S)

S = "Electric & Magnetic Fields"
P("Given V = 3x^{2} + 4y^{2} volts. What is the value of E?",
  ["E = −6x i − 8y j", "E = 6x i + 8y i", "E = 12x i + 16y j", "E = −6x i + 8y j"], 0,
  "E = −∇V = −(∂V/∂x) i − (∂V/∂y) j = ==−6x i − 8y j==.\n• The electric field points in the direction of decreasing potential.\n• ∇ × E = 0 for a static field (conservative field).", sec=S)
P("What is the field (H) due to a toroid having N turns and length l carrying a filamentary current I?",
  ["H = NIl", "H = l/NI", "H = NI^{2}/l", "H = NI/l"], 3,
  "By Ampere's law ∮H·dl = NI → H × l = NI → ==H = NI/l== (l = 2πr, mean length of the toroid).\n• Outside an ideal toroid H = 0.\n• Long solenoid: H = NI/l inside, ≈ 0 outside.", sec=S)
P("The Biot-Savart law giving magnetic flux density B due to a wire carrying current I is",
  ["∮ (μ_{0}/4π) (I^{2} dl × a_{R})/R^{2} = B", "B = ∮ (μ_{0}/4π) (I dl × a_{R})/R^{2}", "B = (1/4πμ_{0}) ∮ I dl/R", "B = ∮ μ_{0}4π (I dl × a_{R})/R^{2}"], 1,
  "Biot–Savart: dB = (μ_{0}/4π) (I dl × a_{R})/R^{2} → ==B = ∮ (μ_{0}/4π) (I dl × a_{R})/R^{2}==.\n• B of an infinite straight wire = μ_{0}I/(2πr).\n• B at the centre of a circular loop = μ_{0}I/(2a).", sec=S)
P("Force experienced by a charge q placed in a static electric field of intensity E is given by",
  ["F = Eq", "F = E^{2}/q", "F = E/q", "F = Eq^{2}"], 0,
  "By definition E = F/q, so ==F = qE==.\n• Lorentz force on a moving charge: F = q(E + v × B).\n• Magnetic force qv × B does no work (it is perpendicular to v).", sec=S)
P("Total magnetic flux coming out of a closed surface is",
  ["1", "zero", "maximum", "minimum"], 1,
  "Gauss's law for magnetism: ∮B·dS = 0 (∇·B = 0) → net flux out of any closed surface is ==zero==.\n• Magnetic flux lines are closed loops; isolated magnetic poles (monopoles) do not exist.", sec=S)
P("Statement A: A uniform plane wave is a transverse electromagnetic wave.\nStatement B: A uniform plane wave can physically exist and represent finite energy.",
  ["Both Statements A and B are true and B is correct explanation of A", "Both Statements A and B are true but B is not explanation of A", "Statement A is true and B is false", "Statement A is false and B is true"], 2,
  "A uniform plane wave has E and H perpendicular to each other and to the direction of travel → it is a TEM wave (A true).\nIt extends to infinity with the same amplitude everywhere, so it would carry infinite energy; it cannot exist physically, it is only an idealisation (B false) → ==Statement A is true and B is false==.\n• Intrinsic impedance of free space η_{0} = E/H = 120π ≈ 377 Ω.", sec=S)
P("A parallel plate capacitor with two dielectric materials is shown in the figure. If the potential difference between one of the plates and the nearest surface of the dielectric is 2 V, then the ratio ε_{1} : ε_{2} is",
  ["1 : 4", "2 : 3", "3 : 2", "4 : 1"], 2,
  "The ε_{2} slab is d/2 thick; the two ε_{1} gaps (each d/4) share the other d/2.\nEach ε_{1} gap drops 2 V → 4 V across ε_{1}, so 10 − 4 = 6 V across the ε_{2} slab.\nE_{1} = 2/(d/4) = 8/d, E_{2} = 6/(d/2) = 12/d.\nD is continuous: ε_{1}E_{1} = ε_{2}E_{2} → ε_{1}/ε_{2} = E_{2}/E_{1} = 12/8 = ==3 : 2==.\n• Normal D is continuous at a charge-free boundary; tangential E is continuous.", fig=(6, 125, 165, 318, 310), sec=S)
P("Statement A: ∮_{S} B · dS = 0 where B = magnetic flux density.\nStatement B: Tubes of magnetic flux have no sources or sinks.",
  ["Statement A is true. Statement B is true and it is explanation for statement A", "Statement A and B are true. But B is not correct explanation for A", "Statement A is true and B is false", "Statement A is false and B is true"], 0,
  "∮B·dS = 0 because flux lines are closed — they have no source or sink (no magnetic monopoles). So both are true and B explains A → ==Statement A is true. Statement B is true and it is explanation for statement A==.\n• Differential form: ∇·B = 0 (Maxwell's equation).", sec=S)
P("Two coils of inductance 4 and 6 Henry are connected in series. If their mutual inductance is 3 Henry, what is the equivalent inductance of the combination if the mutual inductance opposes the self inductance?",
  ["2 H", "1 H", "4 H", "16 H"], 2,
  "Series opposing: L = L_{1} + L_{2} − 2M = 4 + 6 − 6 = ==4 H==.\n• Series aiding: L = 4 + 6 + 6 = 16 H.\n• M = (L_{aid} − L_{opp})/4.", sec=S)
P("All the charges on a charged conducting body remain on the ______ of the body",
  ["Inside", "Surface", "Outside", "Origin"], 1,
  "In electrostatic equilibrium E = 0 inside a conductor, so by Gauss's law the net charge inside is zero → all charge resides on the ==surface==.\n• The conductor surface is an equipotential; E just outside is normal to the surface, E = ρ_{s}/ε_{0}.\n• Charge density is greatest at sharp points (corona, lightning conductors).", sec=S)

S = "Measurements & Instrumentation"
P("A binary ladder D/A converter is constructed by using resistors having",
  ["Individual values", "Only one value", "Only two values", "Only three values"], 2,
  "The R–2R ladder DAC uses ==only two resistor values== (R and 2R), so it is easy to make accurately on a chip.\n• Binary-weighted DAC needs a different resistor for every bit (R, 2R, 4R, 8R …) — hard to match for many bits.\n• Resolution of an n-bit DAC = V_{FS}/(2^{n} − 1).", sec=S)
P("The stroboscope is used to measure",
  ["displacement", "pressure", "speed", "temperature"], 2,
  "A stroboscope flashes light at an adjustable rate; when the flash rate equals the rotation rate, the moving part appears still → it measures rotational ==speed== without contact.\n• Other speed meters: tachogenerator, toothed-rotor (variable reluctance) tachometer, photoelectric tachometer.", sec=S)
P("A digital to analog converter can be considered as a",
  ["decoding device", "encoding device", "multiplexer", "summing amplifier"], 0,
  "A DAC converts a coded binary word back into an analog quantity, so it is a ==decoding device==.\n• An ADC is an encoding device (analog → digital code).", sec=S)
P("Match the following:\nList I (Transducers): (a) Thermocouple (b) Thermistor (c) Strain gauge (d) LVDT\nList II (Characteristics): 1. Modulated output 2. Resistance changes with pressure 3. Negative temperature coefficient 4. Constant temperature at one end",
  ["(a)3 (b)2 (c)4 (d)1", "(a)4 (b)3 (c)2 (d)1", "(a)2 (b)1 (c)4 (d)3", "(a)1 (b)2 (c)3 (d)4"], 1,
  "Thermocouple needs a reference (cold) junction at constant temperature (4); thermistor has a negative temperature coefficient (3); strain gauge resistance changes with pressure/strain (2); LVDT gives an AC (amplitude-modulated) output (1).\nAnswer: ==(a)4 (b)3 (c)2 (d)1==\n• Thermocouple works on the Seebeck effect.\n• Gauge factor of a strain gauge G = (ΔR/R)/(Δl/l).", sec=S)
P("A load cell is essentially a",
  ["Thermistor", "Strain gauge", "Photo voltaic cell", "Photo diode"], 1,
  "A load cell measures force/weight using ==strain gauges== bonded on an elastic member, usually in a Wheatstone bridge.\n• Four active gauges in the bridge give 4 times the output of one gauge and temperature compensation.", sec=S)
P("In an LVDT, the core is made up of a",
  ["Magnetic material", "Non-magnetic material", "High permeability nickel-iron hydrogen annealed material", "Low permeability nickel iron hydrogen annealed"], 2,
  "The movable core of an LVDT is made of ==high-permeability, hydrogen-annealed nickel–iron== so that it gives low harmonics, low null voltage and high sensitivity.\n• The two secondaries are connected in series opposition; output is zero at the null (centre) position.\n• Output phase tells the direction of core movement.", sec=S)
P("A meter reads 127.50 V and the true value of the voltage is 127.43 V. Calculate the static error.",
  ["254.93 V", "127.465 V", "+0.07 V", "−0.07 V"], 2,
  "Static error = measured value − true value = 127.50 − 127.43 = ==+0.07 V==.\n• Static correction = true − measured = −0.07 V.\n• Relative error = 0.07/127.43 ≈ 0.055 %.", sec=S)
P("The resistance of a shunt for a precision grade ammeter can be best measured by",
  ["Kelvin's double bridge", "Schering's bridge", "De Sauty's bridge", "Maxwell's bridge"], 0,
  "An ammeter shunt is a very low resistance (< 1 Ω), measured best by the ==Kelvin's double bridge==, which removes the effect of lead and contact resistances.\n• Medium R (1 Ω–100 kΩ): Wheatstone bridge. High R: megger, loss-of-charge method.\n• Schering → capacitance and dielectric loss; De Sauty → capacitance; Maxwell → inductance.", sec=S)
P("Siemens is a unit for measuring",
  ["Resistance", "Flux density", "Conductance", "Electric field"], 2,
  "Siemens (S) = 1/ohm, the unit of ==conductance== (older name 'mho').\n• Flux density → tesla (Wb/m^{2}); electric field → V/m.", sec=S)
P("If σ is the standard deviation, the probable error is",
  ["σ", "±1.19 σ", "±0.6745 σ", "±0.4125 σ"], 2,
  "Probable error r = ==±0.6745 σ== — half of the readings lie within ±r of the mean.\n• Probable error of the mean = 0.6745 σ/√(n − 1).", sec=S)

S = "Control Systems"
P("When the system in Fig. 1 is subjected to a unit-step input, the system output responds as in Fig. 2 (peak overshoot 0.254 at t = 3 s). The values of K and T from the response curve are",
  ["K = 1.09, T = 1.42", "K = 1.42, T = 1.09", "K = 1, T = 1", "K = 0, T = 0"], 1,
  "M_{p} = 0.254 → ζ = −ln M_{p}/√(π^{2} + ln^{2}M_{p}) = 1.37/3.43 ≈ 0.4.\nt_{p} = π/ω_{d} = 3 → ω_{d} = 1.047 → ω_{n} = 1.047/√(1 − 0.16) ≈ 1.14 rad/s.\nClosed loop: C/R = (K/T)/(s^{2} + s/T + K/T) → 2ζω_{n} = 1/T → T = 1/(2 × 0.4 × 1.14) ≈ 1.09; ω_{n}^{2} = K/T → K ≈ 1.31 × 1.09 ≈ 1.42.\nAnswer: ==K = 1.42, T = 1.09==\n• M_{p} = e^{−ζπ/√(1 − ζ²)}, t_{p} = π/ω_{d}, ω_{d} = ω_{n}√(1 − ζ^{2}).", fig=(8, 128, 570, 530, 862), sec=S)
P("The Nyquist plot of a system passes through the −1 + j0 point. Then the phase margin of the system is",
  ["45°", "90°", "180°", "0°"], 3,
  "Passing through −1 + j0 means |GH| = 1 exactly where ∠GH = −180°. So PM = 180° + ∠GH = ==0°== (and GM = 0 dB) → marginally stable.\n• PM > 0 and GM > 0 dB → stable (minimum-phase system).", sec=S)
P("For the equation s^{3} − 4s^{2} + s + 6 = 0, the number of roots in the left half of the s-plane will be",
  ["0", "1", "2", "3"], 1,
  "s = −1 is a root (−1 − 4 − 1 + 6 = 0). Dividing: (s + 1)(s^{2} − 5s + 6) = (s + 1)(s − 2)(s − 3).\nRoots −1, 2, 3 → ==1== root in the left half.\n• Routh: first column 1, −4, 2.5, 6 → two sign changes → two right-half roots.", sec=S)
P("The steady state error for the system below to a unit step input is",
  ["25%", "0.75%", "6%", "33%"], 0,
  "G(s) = 45/((s + 15)(s + 1)), unity feedback, type 0.\nK_{p} = G(0) = 45/15 = 3 → e_{ss} = 1/(1 + K_{p}) = 1/4 = ==25%==.\n• Type 1: e_{ss}(step) = 0, e_{ss}(ramp) = 1/K_{v}.\n• Type 2: e_{ss}(parabolic) = 1/K_{a}.", fig=(9, 100, 330, 635, 426), sec=S)
P("Mass, in the force–voltage analogy, is analogous to",
  ["charge", "current", "inductance", "resistance"], 2,
  "Force–voltage (F–V) analogy: F ↔ V, M ↔ ==L==, B ↔ R, K ↔ 1/C, x ↔ q, v ↔ i.\n• Force–current (F–I) analogy: F ↔ I, M ↔ C, B ↔ 1/R, K ↔ 1/L, v ↔ V.", sec=S)
P("The step response of a first order system is as shown (y = 0.6 at t = 0.48 s, final value 1). The time constant of the system is",
  ["0.612", "0.524", "0.48", "52.4"], 1,
  "y(t) = 1 − e^{−t/τ} → 0.6 = 1 − e^{−0.48/τ} → e^{−0.48/τ} = 0.4 → 0.48/τ = ln 2.5 = 0.916 → τ = ==0.524 s==.\n• At t = τ the output reaches 63.2 % of the final value; at 4τ, 98 %.", fig=(9, 185, 690, 460, 820), sec=S)
P("Which of the following represents the transfer function of a closed loop control system with negative feedback?",
  ["G", "G/H", "G/(1 − GH)", "G/(1 + GH)"], 3,
  "With negative feedback C/R = ==G/(1 + GH)==.\n• Positive feedback: G/(1 − GH).\n• Sensitivity of closed-loop T to G: S = 1/(1 + GH) — feedback reduces sensitivity.", sec=S)
P("The signal flow graph for a system is given below. The transfer function Y(s)/U(s) for this system is",
  ["(s + 1)/(5s^{2} + 6s + 2)", "(s + 1)/(s^{2} + 6s + 2)", "(s + 1)/(s^{2} + 4s + 2)", "1/(5s^{2} + 6s + 2)"], 0,
  "Forward paths: P_{1} = s^{−1}·s^{−1} = s^{−2}, P_{2} = s^{−1}·1 = s^{−1}.\nLoops: −4s^{−1}, −4, −2s^{−2}, −2s^{−1} — all touch each other and both paths, so Δ_{1} = Δ_{2} = 1.\nΔ = 1 + 4s^{−1} + 4 + 2s^{−2} + 2s^{−1} = 5 + 6s^{−1} + 2s^{−2}.\nT = (s^{−2} + s^{−1})/Δ → multiply by s^{2}: ==(s + 1)/(5s^{2} + 6s + 2)==.\n• Mason: T = Σ P_{k}Δ_{k}/Δ.", fig=(10, 150, 320, 585, 468), sec=S)

S = "Electrical Machines"
P("As the load p.f. of an alternator becomes more leading, the value of generated voltage required to give rated terminal voltage",
  ["increases", "remains unchanged", "decreases", "varies with rotor speed"], 2,
  "With a leading load the armature reaction is magnetising, so less excitation (smaller E) is needed for the same V → E ==decreases==.\n• Lagging load: E > V (positive regulation). Leading load: E can be less than V (negative regulation).", sec=S)
P("Synchronous condenser means",
  ["A synchronous motor with capacitor connected across stator terminals to improve PF", "A synchronous motor operating at full load with leading PF", "An over excited synchronous motor partially supplying mechanical load and also improving PF of the system to which it is connected", "An over excited synchronous motor operating at no load with leading PF to improve the PF of the system"], 3,
  "A synchronous condenser is ==an over-excited synchronous motor running at no load==; it draws leading current and supplies reactive power to improve system p.f.\n• Under-excited → lagging p.f.; normal excitation → unity p.f.\n• V-curves: armature current vs field current (minimum at unity p.f.).", sec=S)
P("It is desired to operate a 3φ, 440 V, 60 Hz induction motor from a 25 Hz source. The voltage that should be applied to the machine if the air gap flux density is to be maintained at its normal value is",
  ["183 V", "1056 V", "105.7 V", "609.7 V"], 0,
  "Flux ∝ V/f, so keep V/f constant: V = 440 × 25/60 = ==183 V==.\n• This is the basis of V/f (scalar) speed control.", sec=S)
P("Which of the following can be obtained by the equivalent circuit of an induction machine?",
  ["Complete performance characteristics of the machine", "Temperature rise in the core", "Type of protection used in the machine", "Design parameters of the winding"], 0,
  "From the equivalent circuit we can find current, p.f., torque, power, losses and efficiency at any slip → the ==complete performance characteristics==.\n• Its parameters come from the no-load and blocked-rotor tests.\n• Circle diagram gives the same information graphically.", sec=S)
P("The advantage of a double squirrel cage induction motor over a single cage rotor is to improve",
  ["Speed regulation", "Power factor", "Slip", "Starting torque"], 3,
  "At starting, current flows mainly in the outer high-resistance cage → high ==starting torque== with low starting current. At running, the inner low-resistance cage carries the current → good efficiency.\n• Outer cage: high R, low X; inner cage: low R, high X.", sec=S)
P("The equivalent resistance of the primary of a transformer having K = 5 and R_{1} = 0.1 Ω when referred to the secondary becomes ______ ohms",
  ["0.5", "0.02", "0.004", "2.5"], 3,
  "R_{1}' = K^{2}R_{1} = 25 × 0.1 = ==2.5 Ω== (K = N_{2}/N_{1}).\n• Referring secondary to primary: R_{2}' = R_{2}/K^{2}.", sec=S)
P("When a 400 Hz transformer is operated at 50 Hz, its kVA rating is",
  ["reduced to 1/8", "increased 8 times", "unaffected", "increased 64 times"], 0,
  "To keep the same core flux (no saturation), V ∝ f must fall to 50/400 = 1/8. The current limit (winding heating) stays the same, so kVA = VI is ==reduced to 1/8==.\n• E = 4.44 f N Φ_{m}.", sec=S)
P("The function of oil in a transformer is to provide",
  ["Insulation and cooling", "Protection against lightning", "Protection against short circuit", "Lubrication"], 0,
  "Transformer oil provides ==insulation and cooling==.\n• Dielectric strength of good oil ≈ 30–40 kV for a 2.5 mm gap (BDV test).\n• Breather (silica gel) keeps moisture out; conservator allows for oil expansion; Buchholz relay detects internal faults.", sec=S)
P("A 25 kVA, 3300/230 V, single phase transformer has iron and copper losses of 350 W and 400 W. The efficiency at 0.8 p.f. is",
  ["96.39%", "97.09%", "98.43%", "98.04%"], 0,
  "Output = 25 × 0.8 = 20 kW; losses = 350 + 400 = 750 W.\nη = 20000/(20000 + 750) = ==96.39%==.\n• Maximum efficiency when copper loss = iron loss, at load fraction x = √(P_{i}/P_{cu,FL}).", sec=S)

S = "Power Systems"
P("If the supply frequency increases, then skin effect is",
  ["increased", "decreased", "unaltered", "infinity"], 0,
  "Skin depth δ = √(2ρ/ωμ) ∝ 1/√f. Higher f → smaller δ → current crowds to the surface more → skin effect is ==increased== (AC resistance rises).\n• Skin effect is absent on DC.\n• It increases with conductor diameter, frequency and permeability; stranded/ACSR conductors reduce it.", sec=S)
P("Base current in amperes is",
  ["Base kVA/(√3 × kV_{Base} (line-line))", "Base kVA/(3 × kV_{Base} (line-line))", "Base kVA/kV_{Base} (line-line)", "Base kVA/2"], 0,
  "For a three-phase system I_{base} = ==Base kVA/(√3 × kV_{LL})==.\n• Z_{base} = (kV_{LL})^{2}/MVA.\n• Change of base: Z_{new} = Z_{old} (MVA_{new}/MVA_{old}) (kV_{old}/kV_{new})^{2}.", sec=S)
P("Reset value of a relay is",
  ["the value of the actuating quantity above which the relay operates", "the value of the actuating quantity below which the relay opens its contact and comes to original position", "the value of the actuating quantity when the fault clears", "the time between the actuating quantity exceeding the pick up value and the instant the relay closes"], 1,
  "Reset (drop-out) value = ==the value of the actuating quantity below which the relay opens its contact and returns to its original position==.\n• Pick-up value = the minimum value at which the relay operates.\n• Reset ratio = drop-out/pick-up (< 1 for over-current relays).", sec=S)
P("A circuit breaker is rated at 1500 A, 1800 MVA, 33 kV, 3-sec, 3 phase oil circuit breaker. The short time rating of the circuit breaker is",
  ["1500 A", "80.3046 kA", "1800 A", "31.492 kA"], 3,
  "Short-time rating = symmetrical breaking current carried for 3 s = MVA/(√3 kV) = 1800/(√3 × 33) = ==31.492 kA==.\n• Making current = 2.55 × 31.492 ≈ 80.3 kA (peak).\n• 1500 A is the normal (continuous) current rating.", sec=S)
P("The potential difference between two points 1 and 2 at distances D_{1} and D_{2} from a conductor carrying charge q (per unit length) is",
  ["(q/πε) ln(D_{2}/D_{1})", "(q/4π) ln(D_{2}/D_{1})", "(2q/πε) ln(D_{2}/D_{1})", "(q/2πε) ln(D_{2}/D_{1})"], 3,
  "E at distance x from a line charge = q/(2πεx). Integrating from D_{1} to D_{2}: V_{12} = ==(q/2πε) ln(D_{2}/D_{1})==.\n• Capacitance of a single-phase line: C = πε_{0}/ln(d/r) F/m.\n• Capacitance to neutral of a 3-phase line: C = 2πε_{0}/ln(d/r).", sec=S)
P("A 3-wire dc distribution makes ______ voltages available.",
  ["one", "two", "three", "four"], 1,
  "A 3-wire DC system (two outers + neutral) gives ==two== voltages: V between outers (for motors) and V/2 between each outer and the neutral (for lamps).\n• It saves copper compared with a 2-wire system for the same power and consumer voltage.", sec=S)
P("The cable size can be reduced by",
  ["use of intersheaths only", "use of capacitance grading only", "use of both intersheaths and capacitance grading", "selecting insulation of very high dielectric strength"], 2,
  "Grading makes the electric stress nearly uniform through the dielectric, so the insulation is used fully and the overall cable diameter for a given voltage is smaller. Both methods — capacitance grading and intersheath grading — achieve this → ==use of both intersheaths and capacitance grading==.\n• Ungraded cable: stress is maximum at the conductor surface, g_{max} = V/(r ln(R/r)).\n• Most economical ungraded size: R/r = e = 2.718.\n• Capacitance grading uses layers of different ε (highest ε next to the conductor).", sec=S)
P("Bundled conductors in EHV transmission systems provide",
  ["increased line reactance", "reduced line capacitance", "reduced voltage gradient", "increased corona loss"], 2,
  "Bundling increases the effective (GMR) radius, so the surface ==voltage gradient is reduced== → less corona loss and radio interference.\n• Bundling also reduces inductance (reactance) and increases capacitance → higher surge impedance loading.", sec=S)
P("For complete protection of a 3-phase line",
  ["Three-phase and three-earth fault relays are required", "Three-phase and two-earth fault relays are required", "Two-phase and two-earth fault relays are required", "Two-phase and one-earth fault relays are required"], 3,
  "Two phase-fault (over-current) relays detect every phase-to-phase fault, and one earth-fault relay (in the residual circuit) detects every earth fault → ==two-phase and one-earth fault relays== give complete protection.", sec=S)
P("Transmission lines are transposed to",
  ["reduce copper loss", "reduce skin effect", "prevent interference with neighbouring telephone lines", "prevent short circuit between any two lines"], 2,
  "Transposition makes each conductor take every position over equal lengths, so the line becomes electrically balanced and induced voltages in nearby communication lines cancel → ==prevents interference with neighbouring telephone lines==.\n• It also equalises the inductance and capacitance of the three phases.", sec=S)
P("Possible faults that may occur on a transmission line are 1. 3-phase fault 2. L–L–G fault 3. L–L fault 4. L–G fault. The decreasing order of severity of the faults from the stability point of view is",
  ["1–2–3–4", "1–4–3–2", "1–3–2–4", "1–3–4–2"], 0,
  "From the stability point of view, the more power transfer a fault blocks, the more severe it is: 3-phase > L–L–G > L–L > L–G → ==1–2–3–4==.\n• L–G faults are the most frequent (≈ 70–80 %), 3-phase the least frequent but most severe.", sec=S)
P("The typical value of short circuit ratio (SCR) for modern alternators is",
  ["1.5 per unit", "1.2 per unit", "1.0 per unit", "0.5 per unit"], 3,
  "Modern (turbo) alternators are designed with SCR ≈ ==0.5 per unit== (0.5–0.7) to save iron and cost.\n• SCR = 1/X_{d} (p.u.). Low SCR → higher synchronous reactance, poorer stability and regulation.\n• Salient-pole (hydro) machines: SCR ≈ 1.0–1.5.", sec=S)

S = "Analog & Digital Electronics"
P("In a common emitter amplifier, the un-bypassed emitter resistor provides",
  ["current shunt feedback", "current series feedback", "voltage shunt feedback", "voltage series feedback"], 1,
  "The un-bypassed R_{E} samples the output (emitter ≈ collector) current and feeds a voltage in series with the input → ==current series feedback== (series–series, transconductance).\n• It raises input and output resistance and stabilises gain: A_{v} ≈ −R_{C}/R_{E}.", sec=S)
P("The switching speed is high for emitter-coupled logic because",
  ["the transistors do not saturate", "negative logic is used", "voltage compensated bias circuit", "multi-emitter transistors are used"], 0,
  "In ECL ==the transistors never saturate== (they work in the active region), so there is no storage delay → fastest logic family (~1 ns).\n• Drawbacks: high power, small noise margin, negative supply (−5.2 V).\n• Multi-emitter transistors are used in TTL.", sec=S)
P("The voltage gain of an amplifier without feedback and with negative feedback respectively are 100 and 20. Determine the feedback factor (β)",
  ["0.04", "0.05", "−0.4", "0.4"], 0,
  "A_{f} = A/(1 + Aβ) → 20 = 100/(1 + 100β) → 1 + 100β = 5 → β = ==0.04== (i.e. 4 %).\n• Desensitivity D = 1 + Aβ = 5; bandwidth increases 5 times.", sec=S)
P("The diffusion capacitance of a forward biased P^{+}N (highly doped P-region) junction diode with a steady state current I depends on",
  ["junction area", "mean life-time of the electrons", "mean life time of the holes", "width of the depleted region"], 2,
  "In a P^{+}N diode almost all the forward current is holes injected from the heavily doped P side into the N side. The stored minority charge is Q = τ_{p}I, so C_{D} = τ_{p}I/(ηV_{T}) depends on ==the mean life time of the holes==.\n• Diffusion capacitance dominates in forward bias; transition (depletion) capacitance dominates in reverse bias.\n• Depletion width matters for transition capacitance, not diffusion capacitance.", sec=S)
P("When used in a circuit the Zener diode is always",
  ["Forward biased", "Determined by Zener voltage", "Reverse biased", "Connected in series"], 2,
  "As a voltage regulator the Zener diode is ==reverse biased== in the breakdown region, connected in parallel (shunt) with the load.\n• Zener breakdown (< 5 V): negative temperature coefficient; avalanche (> 6 V): positive.", sec=S)
P("Which of the following is not an essential element of a d.c. power supply?",
  ["Rectifier", "Filter", "Voltage regulation", "Voltage amplifier"], 3,
  "A DC power supply = transformer → rectifier → filter → regulator. A ==voltage amplifier== is not part of it.\n• Ripple factor: HWR 1.21, FWR 0.48.", sec=S)
P("A photo-diode is exposed to light with an illumination of 2.5 mW/cm^{2}. If the sensitivity of the photo-diode for the given conditions is 37.4 μA/mW/cm^{2}, calculate the reverse current through the device",
  ["14.96 μA", "93.5 μA", "66.84 mA", "66.84 μA"], 1,
  "I = sensitivity × illumination = 37.4 × 2.5 = ==93.5 μA==.\n• A photodiode works in reverse bias; reverse current increases almost linearly with light intensity.", sec=S)
P("Match the following:\n(a) RC coupling (b) Transformer coupling (c) Direct coupling (d) Differential amplifier\n1. Rejects common mode signal 2. Frequency distortion 3. Higher voltage gain 4. DC amplification",
  ["(a)2 (b)3 (c)4 (d)1", "(a)1 (b)2 (c)3 (d)4", "(a)4 (b)3 (c)1 (d)2", "(a)3 (b)1 (c)4 (d)2"], 0,
  "Direct coupling passes DC → DC amplification (4); differential amplifier rejects common-mode signals (1); transformer coupling gives higher voltage gain through impedance matching (3); RC coupling's gain falls at low and high frequencies → frequency distortion (2).\nAnswer: ==(a)2 (b)3 (c)4 (d)1==\n• CMRR = A_{d}/A_{c}; ideally infinite.", sec=S)
P("In a FET, the number of PN junctions at the sides is",
  ["2", "3", "4", "5"], 0,
  "A JFET has a channel with gate regions diffused on ==2== sides, forming two PN junctions (both connected to the gate).\n• JFET is voltage controlled, unipolar, with very high input impedance.", sec=S)

S = "Power Electronics & Drives"
P("The overlap angle of a phase controlled converter would increase on increasing the I. Supply voltage II. Supply frequency III. Load current IV. Source inductance",
  ["I, II and III are correct", "II, III and IV are correct", "I, II, IV are correct", "I, III and IV are correct"], 1,
  "For a converter: cos α − cos(α + μ) = 2ωL_{s}I_{d}/V_{m}.\nμ increases with ω (supply frequency), I_{d} (load current) and L_{s} (source inductance), and decreases when V_{m} increases → ==II, III and IV are correct==.\n• Overlap reduces the average output voltage: ΔV = ωL_{s}I_{d}/π (1-φ full converter) or 3ωL_{s}I_{d}/π (3-φ).", sec=S)
P("A 3 phase semi converter can work as",
  ["converter for α = 0 to 180°", "converter for α = 0 to 90°", "converter for α = 90 to 180°", "converter for α = 0 to 90° and inverter for α = 90 to 180°"], 0,
  "A semi-converter has a free-wheeling action, so output voltage never goes negative; it works only as a rectifier, over ==α = 0 to 180°== (one-quadrant).\n• Full converter: rectifier 0–90°, inverter 90–180° (two-quadrant).\n• Dual converter: four-quadrant.", sec=S)
P("A single phase fully controlled bridge converter supplies a load drawing a ripple free load current. If the triggering angle is 30°, then the input power factor will be",
  ["0.65", "0.78", "0.85", "0.866"], 1,
  "Input p.f. = distortion factor × displacement factor = (2√2/π) cos α = 0.9 × cos 30° = 0.9 × 0.866 = ==0.78==.\n• Supply current is a square wave; its fundamental rms = 0.9 I_{d}.", sec=S)
P("A Triac is equivalent to",
  ["Two SCRs connected in parallel", "Two SCRs connected in antiparallel", "One SCR and one diode connected in parallel", "Two diodes connected in antiparallel"], 1,
  "A TRIAC conducts in both directions with one gate → ==two SCRs connected in antiparallel== (inverse parallel).\n• DIAC = two diodes in antiparallel without a gate (used to trigger TRIACs).\n• RCT = SCR with an antiparallel diode.", sec=S)
P("An SCR triggered by a current pulse applied to the gate-cathode can be turned off",
  ["By applying a pulse to the cathode", "By applying a pulse to the anode", "By applying another pulse of opposite polarity to the gate-cathode", "By reversing the polarity of the anode and cathode voltage"], 3,
  "Once on, the gate loses control. The SCR turns off only when the anode current falls below the holding current, for example ==by reversing the anode–cathode voltage== (natural or forced commutation).\n• GTO can be turned off by a negative gate pulse.", sec=S)
P("Turn-ON and Turn-OFF times of a transistor depend on",
  ["Static charges", "Junction capacitance", "Current gain", "Source inductance"], 1,
  "Switching times are set by charging/discharging the ==junction capacitances== (and stored charge), so they depend on these capacitances.\n• t_{on} = delay time + rise time; t_{off} = storage time + fall time.", sec=S)
P("The snubber circuit used in thyristor circuits is for",
  ["Triggering", "dv/dt protection", "di/dt protection", "Both dv/dt and di/dt protection"], 1,
  "A snubber is a series R–C connected across the thyristor; the capacitor slows the rate of rise of voltage → ==dv/dt protection== (prevents false turn-on).\n• di/dt protection is given by a small inductor in series with the thyristor.\n• R limits the capacitor discharge current at turn-on.", sec=S)
P("A 220 V, 20 A, 1000 rpm separately excited DC motor has an armature resistance of 2.5 Ω. The motor is controlled by a step down chopper with a frequency of 1 kHz. The input DC voltage to the chopper is 250 V. The duty cycle of the chopper for the motor to operate at a speed of 600 rpm delivering rated torque will be",
  ["0.518", "0.608", "0.852", "0.902"], 1,
  "At 1000 rpm: E_{b} = 220 − 20 × 2.5 = 170 V.\nAt 600 rpm: E_{b} = 170 × 600/1000 = 102 V; rated torque → I_{a} = 20 A.\nV = 102 + 20 × 2.5 = 152 V → D = 152/250 = ==0.608==.\n• Buck chopper: V_{o} = D V_{s}.", sec=S)

S = "Digital Processors & DSP"
P("In an 8086 processor the instruction pointer contains 0080 H and the code segment register contains 0050 H. Then the 20-bit address of this instruction will be",
  ["00500 H", "00580 H", "00850 H", "00058 H"], 1,
  "Physical address = CS × 10H + IP = 00500 H + 0080 H = ==00580 H==.\n• Shift the segment value left by one hex digit (× 16), then add the offset.\n• 8086: 20-bit address bus → 1 MB memory; segments of 64 KB.", sec=S)
P("The assembler is",
  ["A compiler that translates statements from high-level language into assembly language", "A program that translates mnemonics into binary code", "An operating system that manages all the programs in the system", "A program that stores data"], 1,
  "An assembler converts assembly-language mnemonics (MOV, ADD …) into machine (binary) code → ==a program that translates mnemonics into binary code==.\n• Compiler: high-level language → machine code (whole program). Interpreter: line by line.", sec=S)
P("In pipelining for a C67x processor the maximum number of execute packets for a fetch packet is",
  ["4", "8", "16", "32"], 1,
  "A C67x fetch packet holds 8 instructions (256 bits). Each execute packet has at least one instruction, so one fetch packet can hold up to ==8== execute packets (when every instruction runs serially).\n• If all 8 run in parallel, the fetch packet is one execute packet.\n• C67x is a VLIW floating-point DSP with 8 functional units.", sec=S)
P("In 8086, if a segment address contains a value 1234 H, then the ending address of the 64 K segment is",
  ["22330 H", "2233F H", "33220 H", "3322F H"], 1,
  "Starting address = 1234 H × 10H = 12340 H. Ending address = 12340 H + FFFF H = ==2233F H==.\n• Each segment is 64 KB (offset 0000–FFFF H).", sec=S)
P("If the 8085 adds 87 H and 79 H, specify the status of the S, Z and CY flags.",
  ["S = 0; CY = 1; Z = 1", "S = 1; Z = 1; CY = 1", "S = 0; CY = 0; Z = 1", "S = 0; CY = 1; Z = 0"], 0,
  "87 H + 79 H = 100 H → 8-bit result 00 H with a carry out.\nResult = 0 → Z = 1; MSB = 0 → S = 0; carry → CY = 1 → ==S = 0; CY = 1; Z = 1==.\n• 8085 flags: S, Z, AC, P, CY.", sec=S)
P("Find the 10-point DFT of the sequence x(n) = δ(n) + δ(n − 5)",
  ["X(k) = e^{−jπk}", "X(k) = (1 + e^{−jπk})", "X(k) = e^{jπk}", "X(k) = (1 − e^{−jπk})"], 1,
  "X(k) = Σ x(n) e^{−j2πkn/N} = 1 + e^{−j2πk·5/10} = ==1 + e^{−jπk}== (= 2 for even k, 0 for odd k).\n• DFT of δ(n − n_{0}) = e^{−j2πkn_{0}/N}.", sec=S)
P("Two auxiliary parameters used to describe the pass band and stop band constraints of an analog low pass filter are",
  ["d = ε/√(A^{2} − 1) and k = Ω_{P}/Ω_{S}", "d = √(A^{2} − 1)/ε and k = Ω_{P}/Ω_{S}", "d = ε/√(A^{2} − 1) and k = Ω_{S}/Ω_{P}", "d = √(A^{2} − 1)/ε and k = Ω_{S}/Ω_{P}"], 0,
  "Discrimination factor ==d = ε/√(A^{2} − 1)== and selectivity factor ==k = Ω_{P}/Ω_{S}== (both less than 1 for a low-pass filter).\n• Butterworth order N ≥ log(1/d)/log(1/k).\n• Chebyshev order N ≥ cosh^{−1}(1/d)/cosh^{−1}(1/k).", sec=S)
P("Port A of the 8255 can be accessed when the pins A1 and A0 are",
  ["A1 = 0; A0 = 0", "A1 = 0; A0 = 1", "A1 = 1; A0 = 0", "A1 = 1; A0 = 1"], 0,
  "8255 port selection: A1A0 = 00 → ==Port A==, 01 → Port B, 10 → Port C, 11 → Control register.\n• Modes: Mode 0 simple I/O, Mode 1 strobed (handshake) I/O, Mode 2 bidirectional (Port A only); BSR mode for Port C bits.", sec=S)
P("The length of the byte count register in 8257 is",
  ["4 bits", "8 bits", "12 bits", "16 bits"], 3,
  "Each 8257 channel has a ==16-bit== terminal count register: the lower 14 bits hold the byte count (up to 16 K) and the upper 2 bits select the DMA operation (read/write/verify).\n• Each channel also has a 16-bit address register.\n• 8257 has 4 channels.", sec=S)
P("The internal program memory range of 8051 with the active-low EA signal high is",
  ["0000 – 00FF H", "0000 – 0FFF H", "0000 – FFFF H", "FF00 – FFFF H"], 1,
  "With EA̅ = 1, the 8051 fetches from its 4 KB on-chip ROM at ==0000–0FFF H==; addresses above 0FFF H go to external memory.\n• EA̅ = 0 → all program fetches from external memory.\n• 8051: 128 bytes internal RAM, 4 KB ROM, 32 I/O lines, two 16-bit timers.", sec=S)

S = "Communication Systems"
P("In frequency multiplexing systems, if the subcarrier frequency deviations are proportional to the centre frequency, the scheme is referred to as having",
  ["a proportional bandwidth format", "a constant bandwidth format", "a variable bandwidth format", "a consistent bandwidth format"], 0,
  "When each subcarrier's deviation is a fixed percentage of its centre frequency, the channel bandwidths grow with frequency → ==proportional bandwidth format== (e.g. IRIG FM/FM telemetry).\n• Constant bandwidth format: the same deviation for every subcarrier.", sec=S)
P("Which one of the following is a digital modulation technique?",
  ["PAM – Pulse Amplitude Modulation", "PCM – Pulse Code Modulation", "PPM – Pulse Position Modulation", "PWM – Pulse Width Modulation"], 1,
  "In ==PCM== the samples are quantised and coded into binary words → a digital technique.\n• PAM, PWM (PDM) and PPM are analog pulse modulations (a pulse parameter varies continuously).\n• PCM bit rate = n × f_{s}; SNR ≈ 6n dB (1.8 + 6n).", sec=S)
P("An audio signal is to be transmitted digitally. Which system is best suited for good fidelity?",
  ["8 bit PCM", "16 bit PCM", "32 bit PCM", "PCM system with non uniform quantizer"], 3,
  "Audio has a large dynamic range and mostly low-level amplitudes. A ==non-uniform quantiser== (companding: μ-law/A-law) gives small steps for weak signals, so the signal-to-quantisation-noise ratio stays good at all levels without raising the bit rate.\n• μ-law (μ = 255) in North America/Japan; A-law (A = 87.6) in Europe/India.", sec=S)
P("A stack pointer is",
  ["A 16-bit register in the microprocessor that indicates the beginning of the stack memory", "A register that decodes and executes 16-bit arithmetic expressions", "The first memory location where a subroutine address is stored", "A register in which flag bits are stored"], 0,
  "The SP is ==a 16-bit register that points to the stack== (top of the stack — the current beginning of the stack area).\n• 8085 stack grows downward: PUSH decrements SP by 2; POP increments by 2.\n• Flags are held in the flag register (PSW with the accumulator).", sec=S)

S = "Renewable Energy"
P("The conversion efficiency of a solar cell with fill factor FF can be calculated as",
  ["P_{max} FF/V_{OC}I_{SC}", "I_{SC}V_{OC} FF/P_{in}", "P_{in}/I_{SC}V_{OC} FF", "V_{SC}I_{OC}/P_{max} FF"], 1,
  "P_{max} = FF × V_{OC} × I_{SC}, so η = P_{max}/P_{in} = ==I_{SC}V_{OC} FF/P_{in}== (P_{in} = incident solar power; the booklet prints it as P_{min}).\n• FF = V_{m}I_{m}/(V_{OC}I_{SC}), typically 0.7–0.85 for silicon cells.", sec=S)
P("Solar beam radiation is measured using",
  ["Anemometer", "Thermometer", "Sunshine recorder", "Pyrheliometer"], 3,
  "A ==pyrheliometer== (always pointing at the sun) measures direct (beam) radiation.\n• Pyranometer → global (beam + diffuse) radiation; with a shading ring → diffuse only.\n• Sunshine recorder (Campbell–Stokes) → hours of bright sunshine.", sec=S)
P("Undercharging of a battery",
  ["Reduces specific gravity of the electrolyte", "Increases specific gravity of the electrolyte", "Produces excessive gassing", "Increases the temperature"], 0,
  "In an undercharged lead-acid cell much of the acid stays as PbSO_{4} on the plates, so the electrolyte's ==specific gravity is reduced== (sulphation).\n• Fully charged ≈ 1.28; discharged ≈ 1.18.\n• Overcharging causes excessive gassing and heating.", sec=S)
P("“The mass of an ion liberated at an electrode is directly proportional to the quantity of electricity.” The above statement is associated with",
  ["Newton's law", "Faraday's law of electromagnetics", "Faraday's law of electrolysis", "Gauss's law"], 2,
  "This is ==Faraday's first law of electrolysis==: m = Z I t (Z = electrochemical equivalent).\n• Second law: masses liberated by the same charge are proportional to the chemical equivalents.\n• Faraday constant F = 96,485 C/mol.", sec=S)
P("The output voltage V_{0} of a buck converter is related to the duty cycle D as",
  ["V_{0} = V_{in} × D^{2}", "V_{0} = V_{in} × D", "V_{0} = V_{in}/D", "V_{0} = V_{in}/D^{2}"], 1,
  "Buck (step-down): ==V_{0} = D V_{in}== (0 < D < 1).\n• Boost: V_{0} = V_{in}/(1 − D). Buck–boost: V_{0} = −D V_{in}/(1 − D).", sec=S)
P("A 10 Ah battery discharged by 2 Ah has",
  ["a state of charge of 20% and a depth of discharge of 80%", "a state of charge of 80% and a depth of discharge of 20%", "a state of charge of 80% and a depth of discharge of 80%", "a state of charge of 20% and a depth of discharge of 20%"], 1,
  "DOD = 2/10 = 20 %; SOC = 100 − 20 = 80 % → ==SOC 80 % and DOD 20 %==.\n• SOC + DOD = 100 %.\n• Deeper discharge shortens the cycle life of a battery.", sec=S)
P("The main constituent of LPG is",
  ["Methane", "Butane", "Hydrogen", "Nitrogen"], 1,
  "LPG is mainly ==butane== (with propane).\n• Natural gas / CNG / biogas → mainly methane.\n• Ethyl mercaptan is added for smell.", sec=S)

S = "Electric Circuits (Part 2)"
P("Mesh analysis is applicable only for networks which are ______ in nature",
  ["Polar", "Planar", "Non-polar", "Non-planar"], 1,
  "Meshes exist only in a ==planar== network (one that can be drawn on a flat sheet without crossing branches). Nodal analysis works for both.\n• Number of mesh equations = b − n + 1.", sec=S)
P("In the circuit given below determine V_{ab}",
  ["2.5 V", "3.5 V", "7 V", "5 V"], 1,
  "Take b as reference. KCL at node a: (1 − V_{a})/2 + 3 = V_{a}/2 (the 3 A source pushes its current through the 1 Ω into node a).\n0.5 + 3 = V_{a} → V_{ab} = ==3.5 V==.\n• The 1 Ω in series with the current source does not affect node voltages.", fig=(20, 120, 225, 525, 352), sec=S)
P("Two resistances are connected in parallel and each dissipates 40 W. The total power supplied by the source equals",
  ["80 watts", "40 watts", "160 watts", "20 watts"], 0,
  "Power is conserved: total = 40 + 40 = ==80 W== (whatever the connection).", sec=S)
P("Norton's theorem results in",
  ["A voltage source with impedance in parallel", "A current source with an impedance in parallel", "A voltage source alone", "A current source alone"], 1,
  "Norton equivalent = ==a current source I_{N} with an impedance in parallel==.\n• Thevenin equivalent = voltage source with series impedance; V_{th} = I_{N}R_{N}.", sec=S)
P("In the circuit given below the voltage across the 20 Ω resistor is 100 V. What is the total voltage V_{s} across the combined circuit?",
  ["100 V", "10 V", "20 V", "200 V"], 3,
  "Current in 20 Ω = 100/20 = 5 A. It also flows through (10 ∥ 5) = 10/3 Ω → branch voltage = 5 × (20 + 10/3) = 116.7 V.\nCurrent in the 10 Ω shunt = 11.67 A → total current = 16.67 A.\nV_{s} = 116.7 + 16.67 × 5 = ==200 V==.", fig=(20, 175, 790, 605, 892), sec=S)
P("For the circuit shown in the figure, the current I is",
  ["3 A", "2 A", "1 A", "0 A"], 2,
  "The 3 V source fixes the right node at 3 V. The 6 A source (with the 4 Ω in series) feeds the left node.\nKCL: 6 = V/1 + (V − 3)/2 → 1.5V = 7.5 → V = 5 V.\nI = (5 − 3)/2 = ==1 A==.\n• The 3 Ω across the voltage source does not change I.", fig=(21, 110, 112, 525, 228), sec=S)
P("For the two port network shown in the figure, Y_{12} is",
  ["Y_{A} + Y_{B}", "Y_{C} + Y_{A}Y_{B}/(Y_{A} + Y_{B})", "−Y_{C}", "Y_{C}"], 2,
  "For a π network: Y_{11} = Y_{A} + Y_{C}, Y_{22} = Y_{B} + Y_{C}, ==Y_{12} = Y_{21} = −Y_{C}==.\n• Short port 1, drive port 2: the current into port 1 flows back through Y_{C}, hence the minus sign.", fig=(21, 130, 385, 430, 510), sec=S)
P("The Thevenin's voltage across the terminals ab of the circuit (dependent current source 4 i_{x}) is",
  ["1 V", "2 V", "0 V", "∞"], 2,
  "The diamond is a dependent source (4 i_{x}). There is no independent source, so nothing can start any current: i_{x} = 0 → the source is also zero → V_{th} = ==0 V==.\n• Such circuits have only R_{th}; find it with a test source.", fig=(21, 110, 715, 400, 815), sec=S)
P("In a source-free series RLC circuit, if the neper frequency is greater than the undamped natural frequency, then the response is",
  ["Over damped", "Under damped", "Critically damped", "Oscillatory"], 0,
  "Neper frequency α = R/2L, undamped natural frequency ω_{0} = 1/√(LC).\nα > ω_{0} → two real, unequal roots → ==over damped==.\n• α = ω_{0} → critically damped; α < ω_{0} → under damped (oscillatory, decaying).", sec=S)
P("In a source-free parallel RLC circuit, R = 4 Ω, L = 8 H, C = 1/2 F. The natural response is",
  ["Over damped", "Critically damped", "Under damped", "Oscillatory"], 2,
  "Parallel RLC: α = 1/(2RC) = 1/(2 × 4 × 0.5) = 0.25 Np/s; ω_{0} = 1/√(LC) = 1/√4 = 0.5 rad/s.\nα < ω_{0} → ==under damped==.\n• Note: for parallel RLC, α = 1/2RC (not R/2L).", sec=S)
P("The phasor domain representation of V_{m} cos(ωt + φ) and V_{m} sin(ωt + φ) are respectively",
  ["V_{m}∠φ and V_{m}∠(φ − 90°)", "V_{m}∠(φ − 90°) and V_{m}∠φ", "V_{m}∠φ and V_{m}∠(φ + 90°)", "V_{m}∠(φ + 90°) and V_{m}∠φ"], 0,
  "With cosine as reference, sin(ωt + φ) = cos(ωt + φ − 90°). So the phasors are ==V_{m}∠φ and V_{m}∠(φ − 90°)==.", sec=S)
P("The admittances of the elements R, L and C respectively are",
  ["R, jωL, 1/jωC", "R, 1/jωL, jωC", "1/R, jωL, 1/jωC", "1/R, 1/jωL, jωC"], 3,
  "Admittance Y = 1/Z: Z_{R} = R, Z_{L} = jωL, Z_{C} = 1/jωC → Y = ==1/R, 1/jωL, jωC==.\n• Y = G + jB; inductive susceptance is negative, capacitive positive.", sec=S)

S = "Electric & Magnetic Fields (Part 2)"
P("The current flowing in a capacitor is called",
  ["Conduction current", "Linear current", "Displacement current", "Constant current"], 2,
  "No charges cross the dielectric; the changing electric field gives J_{d} = ∂D/∂t → ==displacement current==, added by Maxwell to Ampere's law.\n• ∇ × H = J + ∂D/∂t.", sec=S)
P("Intrinsic impedance of free space is",
  ["75 Ω", "73 Ω", "300 Ω", "377 Ω"], 3,
  "η_{0} = √(μ_{0}/ε_{0}) = 120π ≈ ==377 Ω==.\n• 73 Ω is the radiation resistance of a half-wave dipole; 75 Ω is a common coaxial cable impedance.", sec=S)
P("What will be the current passing through a ring-shaped air-cored coil when the number of turns is 800 and the ampere-turns are 2400?",
  ["6 A", "1.5 A", "12 A", "3 A"], 3,
  "MMF = N I → I = 2400/800 = ==3 A==.\n• Reluctance S = l/(μA); flux Φ = MMF/S.", sec=S)
P("What does the expression ½ J · A represent?",
  ["Electric energy density", "Magnetic energy density", "Power density", "Radiation resistance"], 1,
  "W_{m} = ½∫ J·A dv, so ½ J·A is the ==magnetic energy density== (J/m^{3}).\n• Also w_{m} = ½ B·H = ½μH^{2}; electric: w_{e} = ½ D·E = ½εE^{2}.", sec=S)
P("Point charges −10 nC and 10 nC are located in free space at (−1, 0, 0) m and (1, 0, 0) m respectively. What is the energy stored in the field?",
  ["0", "450 nJ", "−450 nJ", "−900 nJ"], 2,
  "W = q_{1}q_{2}/(4πε_{0}r) = 9 × 10^{9} × (−10 × 10^{−9})(10 × 10^{−9})/2 = ==−450 nJ== (r = 2 m).\nThe energy is negative because unlike charges attract — work is released in bringing them together.\n• W = ½ Σ q_{k}V_{k}.", sec=S)
P("Which of the following is zero as applied to electromagnetic fields?",
  ["grad div A", "div grad A", "div curl A", "curl curl A"], 2,
  "Vector identity: ==∇·(∇ × A) = 0== (div of curl is always zero). Also ∇ × (∇V) = 0.\n• div grad = Laplacian ∇^{2}; curl curl A = ∇(∇·A) − ∇^{2}A.", sec=S)
P("Energy stored in a coil is doubled when the current is increased by",
  ["100%", "41.4%", "50%", "35%"], 1,
  "W = ½LI^{2} ∝ I^{2}. Doubling W → I' = √2 I = 1.414 I → increase of ==41.4%==.", sec=S)
P("Magnetostriction is a phenomenon of",
  ["Generation of electricity in ferromagnetic materials", "Generation of magnetism in conductors", "Change in permeability of ferromagnetic materials", "Change in physical dimension of ferromagnetic materials during magnetisation"], 3,
  "Magnetostriction = ==change in the physical dimensions of a ferromagnetic material when it is magnetised==.\n• It causes the 100 Hz hum of transformers.\n• Used in magnetostrictive torque/force transducers and sonar.", sec=S)
P("Which one of the following is not Maxwell's equation for a static electromagnetic field in a linear homogeneous medium?",
  ["∇ · B = 0", "∇ · D = 0", "∮_{C} B · dl = μ_{0}I", "∇^{2}A = μ_{0}J"], 3,
  "∇·B = 0, ∇·D = ρ_{v} (zero in a charge-free region) and Ampere's law ∮B·dl = μ_{0}I are static Maxwell equations.\n==∇^{2}A = μ_{0}J== is not a Maxwell equation; it is the vector Poisson equation for the magnetic potential (correctly ∇^{2}A = −μ_{0}J).\n• Static Maxwell: ∇·D = ρ, ∇·B = 0, ∇ × E = 0, ∇ × H = J.", sec=S)
P("The inductance of a long solenoid with length 1000 mm wound with 3000 turns on a cylindrical paper tube of 60 mm diameter is",
  ["3.2 μH", "3.2 mH", "32 mH", "3.2 H"], 2,
  "L = μ_{0}N^{2}A/l. A = π(0.03)^{2} = 2.83 × 10^{−3} m^{2}.\nL = 4π × 10^{−7} × 9 × 10^{6} × 2.83 × 10^{−3}/1 ≈ 0.032 H = ==32 mH==.\n• L ∝ N^{2}: doubling the turns makes L four times.", sec=S)

S = "Measurements & Instrumentation (Part 2)"
P("If a moving iron type ammeter is connected in a circuit and we interchange its connections, then",
  ["It will give no deflection", "Its reading will not change", "It will deflect in the opposite direction", "It will burn out"], 1,
  "Deflecting torque ∝ I^{2}, so reversing the current does not change the torque → ==its reading will not change== (MI meters work on AC and DC).\n• PMMC: torque ∝ I → reversing gives reverse deflection; DC only.\n• MI scale is non-uniform (crowded at the start).", sec=S)
P("In which of the circuits are the ammeter and the voltmeter correctly connected?",
  ["circuit a", "circuit b", "circuit c", "circuit d"], 3,
  "An ammeter must be in series with the load and a voltmeter across (in parallel with) the load, with + terminals towards the positive supply. Only ==circuit d== does this.\n• Ammeter: very low resistance; voltmeter: very high resistance.\n• A voltmeter in series (as in a) reads almost the full supply voltage and the current is nearly zero.", fig=(24, 95, 360, 725, 560), sec=S)
P("The simplest and most convenient form of detector used in a Wheatstone bridge for the audio frequency range is",
  ["Galvanometer", "Vibration Galvanometer", "Pair of Head phones", "Cathode Ray tube Indication"], 2,
  "For AC bridges at audio frequencies (≈ 250 Hz–4 kHz) a ==pair of headphones== is the simplest null detector (silence at balance).\n• Vibration galvanometer: power frequencies (5 Hz–1 kHz).\n• Tuned amplifier / CRO: higher frequencies.", sec=S)
P("A harmonic distortion analyzer is used to",
  ["Measure the amplitude of each harmonic", "Measure the RMS value of the fundamental frequency component", "Measure all harmonics except the fundamental frequency component", "Display the RMS value of each harmonic on CRO"], 2,
  "A distortion analyser rejects (notches out) the fundamental and measures what remains → it ==measures all harmonics together, except the fundamental== (total harmonic distortion).\n• A wave analyser / spectrum analyser measures each harmonic separately.", sec=S)
P("Maxwell's inductance–capacitance bridge is used to measure",
  ["Very low Q coils (Q < 1)", "Low Q coils (1 < Q < 10)", "Medium Q coils (Q = 0)", "High Q coils (Q > 10)"], 1,
  "Maxwell's L–C bridge is suited to coils with ==1 < Q < 10== (medium Q).\n• Hay's bridge → high Q (Q > 10).\n• Owen's / Anderson's bridge → low Q and a wide range of inductances.\n• Maxwell is not suitable for Q > 10 (balance becomes difficult).", sec=S)
P("In an a.c. bridge the opposite arms Z_{b} and Z_{c} are 300∠−90° and 200∠0° respectively. The other arm Z_{a} is given as 100∠+50°. For the balanced condition Z_{d} will be",
  ["600∠−40°", "600∠140°", "600∠−140°", "150∠14°"], 2,
  "At balance the products of opposite arms are equal: Z_{a}Z_{d} = Z_{b}Z_{c}.\nZ_{d} = (300∠−90° × 200∠0°)/(100∠50°) = 600∠(−90° − 50°) = ==600∠−140°==.\n• Magnitude condition: |Z_{a}||Z_{d}| = |Z_{b}||Z_{c}|; angle condition: θ_{a} + θ_{d} = θ_{b} + θ_{c}.", sec=S)
P("The damping torque in a measuring instrument can be produced by",
  ["Eddy current", "Gravity control", "Electro statically", "Thermally"], 0,
  "Damping methods: air friction, fluid friction and ==eddy current== damping (the most efficient, used in PMMC and energy meters).\n• Gravity and spring give controlling torque, not damping.", sec=S)
P("A megger is used for testing",
  ["Open circuit only", "Short circuit only", "Both open, short circuits, earth resistance and insulation", "Low resistances only"], 2,
  "A megger (insulation tester, 500 V–5 kV hand generator) measures very high resistance, so it checks ==insulation, earth resistance and open/short circuits==.\n• Earth-tester (a special megger) measures earth electrode resistance.", sec=S)
P("Creeping in an energy meter can be prevented by providing",
  ["One hole on the disc", "Two holes on opposite sides of the disc", "Extra voltage coil in the meter", "By a magnet"], 1,
  "Creeping = slow rotation of the disc on no load. It is stopped by drilling ==two holes on opposite sides of the disc== (the disc stops when a hole comes under the shunt magnet pole).\n• A small iron piece on the spindle attracted by the brake magnet is another method.", sec=S)
P("In the two wattmeter method of 3 phase power measurement, when does one wattmeter read negative?",
  ["When power factor is unity", "When power factor is 0.5", "When power factor is less than 0.5", "When power factor is greater than 0.5 and less than unity"], 2,
  "W_{1} = VI cos(30° − φ), W_{2} = VI cos(30° + φ). W_{2} < 0 when φ > 60°, i.e. ==p.f. < 0.5==.\n• p.f. = 0.5 → one reading zero; p.f. = 1 → both equal.\n• tan φ = √3 (W_{1} − W_{2})/(W_{1} + W_{2}).", sec=S)

S = "Control Systems (Part 2)"
P("In an open loop control system, which of the following is not present?",
  ["Comparator", "Controller", "Actuator", "Reference"], 0,
  "An open-loop system has no feedback, so there is no ==comparator== (error detector).\n• Closed loop: accurate, less sensitive to disturbances, but may become unstable.", sec=S)
P("______ can be extended to systems which are time-varying",
  ["Bode–Nyquist stability methods", "Transfer functions", "Root locus design", "State model representations"], 3,
  "Transfer functions (and Bode, Nyquist, root locus based on them) apply only to linear time-invariant systems with zero initial conditions. ==State models== also handle time-varying, non-linear and multi-input multi-output systems.\n• ẋ = Ax + Bu, y = Cx + Du; T(s) = C(sI − A)^{−1}B + D.", sec=S)
P("In a stable control system, saturation can cause",
  ["low-level oscillations", "high-level oscillations", "conditional stability", "over damping"], 0,
  "Saturation is a non-linearity; in an otherwise stable system it can set up limit cycles — ==low-level oscillations==.\n• Describing function method is used to predict limit cycles.", sec=S)
P("Which of the following devices is used for conversion of co-ordinates?",
  ["Microsyn", "Selsyn", "Synchro-resolver", "Synchro-transformer"], 2,
  "A ==synchro-resolver== (two perpendicular windings) converts polar to rectangular co-ordinates and vice versa.\n• Synchro transmitter + control transformer → error detector.\n• Microsyn → small angular displacement sensor in gyros.", sec=S)
P("An AC servomotor resembles a",
  ["Two phase induction motor", "Three phase induction motor", "Direct current series motor", "Universal motor"], 0,
  "An AC servomotor is a ==two-phase induction motor== (reference + control winding, 90° apart) with a high-resistance rotor (high R/X) for linear, drooping torque–speed characteristics.\n• High rotor resistance also prevents single-phasing (running on one winding).", sec=S)
P("The frequency and time domain are related through",
  ["Laplace Transform and Fourier Integral", "Laplace Transform", "Fourier Integral", "Nyquist criterion"], 0,
  "Both the ==Laplace transform and the Fourier integral== link time-domain and frequency-domain descriptions (Fourier is the Laplace transform on the jω axis).\n• Correlation: M_{r} ↔ ζ, ω_{r} and bandwidth ↔ ω_{n}.", sec=S)
P("The unit step response of the system is 1 − e^{−t}(1 + t). The system is",
  ["Unstable", "Stable", "Critically stable", "Stability depends upon the input"], 1,
  "The response settles to 1 as t → ∞ (e^{−t} → 0), so the system is ==stable==. It corresponds to C/R = 1/(s + 1)^{2} — a critically damped (ζ = 1) second-order system, not 'critically stable'.\n(The booklet prints the exponent without its minus sign.)\n• Critically (marginally) stable = sustained oscillations (poles on the jω axis).", sec=S)
P("The system with characteristic equation s^{3} + Ks^{2} + 9s + 18 = 0 has the capability to have sustained oscillations. Then the value of K and the frequency of sustained oscillation ω_{n} are respectively",
  ["4, 5", "4, 6", "2, 3", "2, 5"], 2,
  "Routh s^{1} row: (9K − 18)/K = 0 → K = 2.\nAuxiliary equation: Ks^{2} + 18 = 2s^{2} + 18 = 0 → s = ±j3 → ω = 3 rad/s → ==2, 3==.\n• For s^{3} + as^{2} + bs + c: marginal when ab = c, ω = √b.", sec=S)
P("In case of a type-1 system, the steady state error for an acceleration input is",
  ["unity", "infinity", "zero", "10"], 1,
  "For a parabolic (acceleration) input e_{ss} = 1/K_{a}; a type-1 system has K_{a} = 0 → e_{ss} = ==infinity==.\n• Type 1: step error 0, ramp error 1/K_{v}, parabolic error ∞.\n• Type 2: step 0, ramp 0, parabolic 1/K_{a}.", sec=S)
P("A control system is defined by the relationship d^{2}x/dt^{2} + 6 dx/dt + 5x = 12(1 − e^{−2t}). The response of the system as t → ∞ is",
  ["x = 6", "x = 2", "x = 2.4", "x = −2"], 2,
  "As t → ∞ all derivatives → 0 and the input → 12. So 5x = 12 → x = ==2.4==.\n• Final value theorem: x(∞) = lim_{s→0} sX(s).\n• Roots of s^{2} + 6s + 5 are −1 and −5 → stable, so a final value exists.", sec=S)
P("The transfer function of a system is given as 100/(s^{2} + 20s + 100). This system is",
  ["an over damped system", "an under damped system", "a critically damped system", "an unstable system"], 2,
  "ω_{n}^{2} = 100 → ω_{n} = 10; 2ζω_{n} = 20 → ζ = 1 → ==critically damped== (double pole at s = −10).\n• ζ < 1 under damped; ζ > 1 over damped; ζ = 0 undamped (sustained oscillation).", sec=S)
P("For the block diagram shown, the ratio Y(s)/U(s) is",
  ["G_{1}(1 + H_{1}G_{2})/(1 − G_{1}H_{2}G_{2}H_{1}G_{1})", "G_{1}(1 − H_{1}G_{2})/(1 − G_{1}H_{2}G_{2}H_{1}G_{1})", "G_{1}(1 − H_{1}G_{2})/(1 + G_{1}H_{2}G_{2}H_{1}G_{1})", "G_{1}(1 + H_{1}G_{2})/(1 + G_{1}H_{2}G_{2}H_{1}G_{1})"], 1,
  "Put V = 0. Let e_{1}, e_{2} be the outputs of the two summers.\ne_{2} = −H_{1}G_{1}e_{1}; e_{1} = U − H_{2}G_{2}e_{2} = U + G_{1}H_{1}G_{2}H_{2}e_{1} → e_{1} = U/(1 − G_{1}H_{1}G_{2}H_{2}).\nY = G_{1}e_{1} + G_{2}e_{2} = G_{1}(1 − H_{1}G_{2})e_{1} → Y/U = ==G_{1}(1 − H_{1}G_{2})/(1 − G_{1}H_{1}G_{2}H_{2})==.\n(The booklet prints the denominator as 1 − G_{1}H_{2}G_{2}H_{1}G_{1}; the intended loop gain is G_{1}H_{1}G_{2}H_{2}.)\n• The loop through both negative summers has an overall positive sign, hence 1 − loop gain.", fig=(27, 160, 575, 668, 752), sec=S)

S = "Electrical Machines (Part 2)"
P("A 10 pole, 25 Hz alternator is directly coupled to and is driven by a 60 Hz synchronous motor. Then the number of poles in the synchronous motor is",
  ["12 poles", "48 poles", "24 poles", "6 poles"], 2,
  "Common speed N = 120f/P = 120 × 25/10 = 300 rpm.\nMotor: P = 120 × 60/300 = ==24 poles==.\n• This is a frequency-changer set (60 Hz → 25 Hz).", sec=S)
P("Match column I with column II and select the correct answer.\n(a) Interpoles (b) Three point starter (c) Dummy coils (d) Equalising ring\n1. Lap winding 2. DC machine commutation 3. DC shunt motor 4. Wave winding",
  ["(a)1 (b)2 (c)4 (d)3", "(a)2 (b)3 (c)4 (d)1", "(a)3 (b)4 (c)1 (d)2", "(a)2 (b)3 (c)1 (d)4"], 1,
  "Interpoles improve commutation (2); three-point starter is for the DC shunt motor (3); dummy coils are used in wave winding to balance the slots (4); equalising rings are used in lap winding (1).\nAnswer: ==(a)2 (b)3 (c)4 (d)1==\n• Lap: A = P parallel paths (high current, low voltage). Wave: A = 2 (high voltage, low current).", sec=S)
P("The synchronous speed of a linear induction motor depends on",
  ["Width of the pole pitch", "No. of poles", "Supply frequency", "Both (A) and (C)"], 3,
  "Linear synchronous speed v_{s} = 2τf (τ = pole pitch) → it depends on ==pole pitch and supply frequency==, not on the number of poles.\n• Uses: traction (maglev), conveyors, sliding doors.", sec=S)
P("Starting torque can be obtained in a single phase induction motor with identical main and auxiliary windings by connecting",
  ["A capacitor across the mains", "A capacitor in series with the machine", "A capacitor in series with the auxiliary winding", "The main and auxiliary winding in series"], 2,
  "A ==capacitor in series with the auxiliary winding== shifts its current ahead of the main-winding current, producing a rotating field and starting torque.\n• Capacitor-start: high starting torque (≈ 80° phase split).\n• Split-phase: phase shift by high R/X auxiliary winding (≈ 30°).", sec=S)
P("A 6-pole, 50 Hz, 3-φ induction motor is running at 950 rpm and has a rotor copper loss of 5 kW. Its rotor input is ______ kW",
  ["100", "10", "95", "5.3"], 0,
  "N_{s} = 1000 rpm → s = (1000 − 950)/1000 = 0.05.\nRotor copper loss = s × rotor input → rotor input = 5/0.05 = ==100 kW==.\n• P_{2} : P_{cu2} : P_{mech} = 1 : s : (1 − s).", sec=S)
P("In a 100 kVA, 1100/220 V, 50 Hz single phase transformer with 2000 turns on the high voltage side, the open circuit test gives 220 V, 91 A, 5 kW on the low voltage side. The core loss component of current is approximately",
  ["9.1 A", "22.7 A", "45 A", "91 A"], 1,
  "I_{w} = P_{0}/V_{0} = 5000/220 ≈ ==22.7 A==.\n• Magnetising component I_{μ} = √(I_{0}^{2} − I_{w}^{2}).\n• R_{0} = V_{0}/I_{w}, X_{0} = V_{0}/I_{μ}.", sec=S)
P("For a 'P' pole machine, the relation between electrical and mechanical degrees is",
  ["θ_{elec} = (2/P) θ_{mech}", "θ_{elec} = (4/P) θ_{mech}", "θ_{elec} = θ_{mech}", "θ_{elec} = (P/2) θ_{mech}"], 3,
  "One pair of poles = 360° electrical, so ==θ_{elec} = (P/2) θ_{mech}==.\n• Similarly ω_{elec} = (P/2) ω_{mech}.", sec=S)
P("Why is the armature core of a dc machine laminated?",
  ["to reduce hysteresis loss", "to reduce eddy current loss", "to improve voltage regulation", "to reduce armature reaction"], 1,
  "Thin insulated laminations break the paths of the induced circulating currents → ==reduce eddy current loss== (∝ t^{2}).\n• Hysteresis loss is reduced by using silicon steel (low hysteresis coefficient).", sec=S)
P("A 50 kW, 200 V DC shunt motor has an armature resistance of 1 Ω and shunt field resistance of 100 Ω. At no load, the motor draws 6 A from a 200 V supply and runs at 1000 rpm. What is the total copper loss of the machine?",
  ["400 W", "16 W", "36 W", "416 W"], 3,
  "I_{sh} = 200/100 = 2 A; I_{a} = 6 − 2 = 4 A.\nArmature Cu loss = 4^{2} × 1 = 16 W; field Cu loss = 200 × 2 = 400 W.\nTotal = ==416 W==.\n• Rotational loss at no load = input − Cu loss = 1200 − 416 = 784 W.", sec=S)
P("The residual magnetism of a self excited dc generator is lost. To build up its emf again the",
  ["field winding must be replaced", "armature connection must be reversed", "field winding connections must be reversed", "field winding must be excited by low voltage dc supply"], 3,
  "With no residual flux there is nothing to start the build-up. 'Flashing' the field — ==exciting the field winding from a low voltage DC supply== for a short time — restores the residual magnetism.\n• Other build-up conditions: field mmf must aid the residual flux; field resistance < critical resistance; speed > critical speed.", sec=S)
P("Speed control of a DC shunt motor in both directions can be obtained by",
  ["Armature resistance control method", "Ward Leonard method", "Field diverter method", "Armature voltage control method"], 1,
  "The ==Ward Leonard== system feeds the armature from a separate generator whose voltage can be varied smoothly from zero to full in either polarity → wide, smooth speed control in both directions.\n• Drawbacks: costly (three machines), low efficiency.", sec=S)

S = "Power Systems (Part 2)"
P("In a short line, the regulation at leading power factor is",
  ["IR cos φ_{r} + IX sin φ_{r}", "IX cos φ_{r} + IR sin φ_{r}", "IR cos φ_{r} − IX sin φ_{r}", "IX cos φ_{r} − IR sin φ_{r}"], 2,
  "Voltage drop ≈ IR cos φ ± IX sin φ: + for lagging, − for leading → ==IR cos φ_{r} − IX sin φ_{r}== (divide by V_{r} for per-unit regulation).\n• At leading p.f. regulation can be zero or negative.\n• Zero regulation when tan φ = R/X (leading).", sec=S)
P("A 20,000 kVA transformer with 10% reactance will have a reactance of ______ at 10,000 kVA base.",
  ["10%", "20%", "15%", "5%"], 3,
  "%X_{new} = %X_{old} × (kVA_{new}/kVA_{old}) = 10 × 10,000/20,000 = ==5%==.\n• Per-unit impedance is directly proportional to the base kVA.", sec=S)
P("The sequence components of voltages for balanced line-to-neutral voltages V_{an} = 220∠0°, V_{bn} = 220∠−120°, V_{cn} = 220∠120° kV are",
  ["V_{0} = 0 kV, V_{1} = 220∠0° kV and V_{2} = 0 kV", "V_{0} = 220 kV, V_{1} = 220∠120° kV and V_{2} = 0 kV", "V_{0} = 0 kV, V_{1} = 0 kV and V_{2} = 0 kV", "V_{0} = 120∠0° kV, V_{1} = 0 kV and V_{2} = 120∠0° kV"], 0,
  "A balanced set in the abc order is purely positive sequence: ==V_{0} = 0, V_{1} = 220∠0° kV, V_{2} = 0==.\n• V_{0} = (V_{a} + V_{b} + V_{c})/3; V_{1} = (V_{a} + aV_{b} + a^{2}V_{c})/3; V_{2} = (V_{a} + a^{2}V_{b} + aV_{c})/3, with a = 1∠120°.", sec=S)
P("A 2 pole, 50 Hz, 11 kV synchronous generator with a rating of 120 MW and 0.87 lagging power factor has a moment of inertia of 12000 kg-m^{2}. The constants H and M are",
  ["H = 4.2933 MJ/MVA and M = 0.0658 MJs/elec. degree", "H = 0.0658 MJ/MVA and M = 4.2933 MJs/elec. degree", "H = 4.2933 MJs/elec. degree and M = 0.0658 MJ/MVA", "H = 0.0658 MJs/elec. degree and M = 4.2933 MJ/MVA"], 0,
  "ω = 2π × 3000/60 = 314.16 rad/s → KE = ½Jω^{2} = 0.5 × 12000 × 314.16^{2} ≈ 592.2 MJ.\nG = 120/0.87 = 137.93 MVA → H = 592.2/137.93 = 4.2933 MJ/MVA.\nM = GH/(180f) = 592.2/9000 = 0.0658 MJ-s/elec. degree.\nAnswer: ==H = 4.2933 MJ/MVA and M = 0.0658 MJs/elec. degree==\n• Swing equation: M d^{2}δ/dt^{2} = P_{m} − P_{e}.", sec=S)
P("The phase comparators in static relays and electro-mechanical relays normally are",
  ["sine and cosine comparators respectively", "cosine and sine comparators respectively", "both are cosine comparators", "both are sine comparators"], 1,
  "Static relays normally use ==cosine-type phase comparators== (coincidence-time type, operate when the angle between inputs is within ±90°), while induction-type electromechanical relays act as ==sine comparators== (torque ∝ sin of the angle between fluxes).\n• Amplitude and phase comparators are duals of each other.", sec=S)
P("The capacity factor of a plant is equal to",
  ["maximum load/average load", "average load/maximum load", "maximum load/plant capacity", "average load/plant capacity"], 3,
  "Capacity (plant) factor = ==average load/plant (rated) capacity==.\n• Load factor = average load/maximum demand.\n• Demand factor = maximum demand/connected load; diversity factor = Σ individual max demands/max demand of the system (≥ 1).", sec=S)
P("Large size steam power plants and nuclear plants are suitable for",
  ["base loads", "intermediate loads", "peak loads", "both base and peak loads"], 0,
  "They have high capital cost, low running cost and take long to start → best run continuously at ==base loads==.\n• Peak loads: gas turbines, pumped storage, diesel, hydro.", sec=S)
P("The function of an economiser is to",
  ["heat the feed water using exhaust steam", "heat the feed water using exhaust gases", "heat the incoming air using exhaust gases", "heat the cooling water using exhaust steam"], 1,
  "An economiser ==heats the feed water using the hot exhaust (flue) gases== before it enters the boiler.\n• Air pre-heater: heats combustion air using flue gases.\n• Superheater: raises steam temperature above saturation.", sec=S)

S = "Analog & Digital Electronics (Part 2)"
P("Which logic family exhibits relatively higher power dissipation per gate?",
  ["TTL", "ECL", "CMOS", "NMOS"], 1,
  "==ECL== has the highest power dissipation (≈ 25–60 mW per gate) because its transistors always conduct (non-saturated).\n• CMOS has the lowest static power.\n• Speed: ECL fastest; CMOS slowest (classic families).", sec=S)
P("Using 10's complement, subtract: (52532 − 3250)",
  ["49282", "149282", "58578", "161828"], 0,
  "10's complement of 03250 = 96750. 52532 + 96750 = 149282 → discard the end carry → ==49282==.\n• A carry means the result is positive; no carry → take the 10's complement of the sum and put a minus sign.", sec=S)
P("Convert (0.6875)_{10} to binary",
  ["(1.0100)_{2}", "(0.1011)_{2}", "(1.1011)_{2}", "(0.0100)_{2}"], 1,
  "Multiply by 2 repeatedly: 0.6875 → 1.375 (1) → 0.75 (0) → 1.5 (1) → 1.0 (1) → ==(0.1011)_{2}==.\n• Check: 0.5 + 0.125 + 0.0625 = 0.6875.", sec=S)
P("The simplified form of the Boolean function Y = A̅B̅C̅ + A̅BC̅ + AB̅C̅ + ABC̅ is",
  ["C̅", "C", "A̅B̅", "AB"], 0,
  "Y = C̅(A̅B̅ + A̅B + AB̅ + AB) = C̅ × 1 = ==C̅==.\n• All four combinations of A and B are present, so A and B drop out.", sec=S)
P("The voltage gain of a CE amplifier (with an un-bypassed emitter resistor) is",
  ["R_{c}/R_{e}", "−R_{c}/R_{e}", "R_{e}/R_{c}", "−R_{e}/R_{c}"], 1,
  "With R_{E} un-bypassed (β large), A_{v} ≈ ==−R_{C}/R_{E}==; the minus sign shows the 180° phase shift of a CE stage.\n• With R_{E} bypassed: A_{v} = −R_{C}/r_{e} (much larger).", sec=S)
P("The operating frequency of a Wien-Bridge oscillator is given by",
  ["1/(2π√(LC))", "1/(2πRC)", "1/(4π√(LC))", "1/(29RC)"], 1,
  "Wien bridge (equal R and C): ==f = 1/(2πRC)==; the amplifier gain must be at least 3 (feedback factor 1/3, zero phase shift).\n• RC phase shift oscillator: f = 1/(2πRC√6), gain ≥ 29.\n• LC (Colpitts/Hartley): f = 1/(2π√(LC_{eq})).", sec=S)
P("The group of bits 11001 is serially shifted into a 5-bit parallel output shift register with initial state 01110. After three clock pulses the register will contain",
  ["01110", "00001", "00101", "00110"], 2,
  "Bits enter LSB first (1, then 0, then 0), each clock shifting the register right:\n01110 → 10111 → 01011 → ==00101==.\n• A SIPO register needs n clocks to load n bits.", sec=S)
P("The number of control (select) lines in an 8 to 1 multiplexer is",
  ["1", "3", "4", "8"], 1,
  "2^{n} = 8 inputs → n = ==3== select lines.\n• A 16 : 1 MUX needs 4 select lines.\n• A MUX with n select lines can realise any function of n + 1 variables.", sec=S)
P("How many flip-flops will be complemented in a 10-bit binary ripple counter to reach the next count after the count 0111111111?",
  ["5", "10", "1", "9"], 1,
  "0111111111 + 1 = 1000000000: every one of the ==10== bits changes (nine 1s become 0 and the MSB becomes 1).\n• Worst-case ripple delay = n × t_{pd} (here 10 flip-flop delays).", sec=S)
P("For the non-inverting amplifier circuit shown, the input voltage is 2 V peak to peak. Find the peak to peak output voltage",
  ["10", "12", "6", "18"], 1,
  "Gain = 1 + R_{f}/R_{1} = 1 + 5k/1k = 6 → V_{out} = 6 × 2 = ==12 V (p-p)==, in phase with the input.\n• Inverting amplifier gain = −R_{f}/R_{1}.\n• Voltage follower: gain = 1.", fig=(32, 270, 650, 560, 778), sec=S)
P("Give the number of bytes stored in a memory unit of size 2T × 8",
  ["2^{41}", "2^{40}", "2^{31}", "2^{30}"], 0,
  "1 T (tera) = 2^{40}. 2T × 8 bits = 2 × 2^{40} words of one byte each = ==2^{41} bytes==.\n• K = 2^{10}, M = 2^{20}, G = 2^{30}, T = 2^{40}.\n• Address lines needed = 41.", sec=S)

S = "Power Electronics & Drives (Part 2)"
P("In a three phase half wave rectifier, the output voltage is equal to",
  ["The most positive input phase voltage at any instant", "The difference of most positive and most negative input phases at any instant", "The average value of the three phase voltages", "The difference of the two positive phase voltages"], 0,
  "Only the diode of the phase with the highest voltage conducts (common-cathode), so the output follows ==the most positive phase voltage at any instant==.\n• 3-φ half wave: V_{dc} = 3√3V_{m}/(2π) = 0.827V_{m}, ripple frequency 3f.\n• 3-φ bridge: output = most positive − most negative (line voltage); ripple 6f.", sec=S)
P("A DC battery is charged from its internal EMF of 140 V to 170 V from a 300 V DC source through a chopper. The battery has an internal resistance of 1 Ω. For a constant charging current of 10 A, the range of duty cycle is",
  ["0.5 to 0.6", "0.45 to 0.6", "0.5 to 0.65", "0.45 to 0.65"], 0,
  "Chopper output = E + IR: start 140 + 10 = 150 V, end 170 + 10 = 180 V.\nD = V_{o}/300 → 150/300 = 0.5 to 180/300 = 0.6 → ==0.5 to 0.6==.", sec=S)
P("A half controlled single phase bridge rectifier is supplying an RL load. It is operated at a firing angle α and the load current is continuous. The fraction of the cycle that the free wheeling diode conducts is",
  ["1/2", "1 − α/π", "α/2π", "α/π"], 3,
  "In each half cycle the load current free-wheels from 0 to α (until the next thyristor fires) → α out of every π → fraction = ==α/π==.\n• The thyristors and diodes each conduct for (π − α) per cycle.\n• V_{dc} = (V_{m}/π)(1 + cos α).", sec=S)
P("A single phase inverter has a square wave output voltage. What is the percentage of the 5th harmonic component in relation to the fundamental component?",
  ["40%", "30%", "20%", "10%"], 2,
  "A square wave contains only odd harmonics with amplitude V_{n} = V_{1}/n. So V_{5}/V_{1} = 1/5 = ==20%==.\n• V_{1} (peak) = 4V_{dc}/π; rms fundamental = 0.9 V_{dc}.\n• THD of a square wave ≈ 48.3 %.", sec=S)
P("To convert a VSI (Voltage Source Inverter) into a CSI (Current Source Inverter), insert a large",
  ["Inductor in series with DC supply", "Capacitor in parallel with DC supply", "Inductor in parallel with DC supply", "Capacitor in series with DC supply"], 0,
  "A ==large inductor in series with the DC supply== keeps the input current nearly constant → current source inverter.\n• VSI has a large capacitor across the DC link (stiff voltage).\n• CSI is inherently short-circuit proof; no freewheeling diodes needed.", sec=S)
P("In a three phase voltage source inverter operating in square wave mode, the output voltage will be free from",
  ["3rd harmonic", "7th harmonic", "11th harmonic", "13th harmonic"], 0,
  "In a balanced 3-φ six-step inverter the line voltages contain no triplen harmonics → free from the ==3rd harmonic== (and 9th, 15th …).\n• Harmonics present: 6k ± 1 → 5, 7, 11, 13 …", sec=S)
P("Match (Sections of a power supply / Elements used):\n(a) Reference sources (b) Error detector (c) Control devices (d) Current limit\n1. Op amp 2. BJT 3. Zener diode 4. Short circuit protection",
  ["(a)3 (b)1 (c)2 (d)4", "(a)3 (b)2 (c)1 (d)4", "(a)4 (b)2 (c)1 (d)3", "(a)4 (b)1 (c)2 (d)3"], 0,
  "Reference → Zener diode (3); error detector/amplifier → op amp (1); control (series pass) element → BJT (2); current limit → short-circuit protection (4).\nAnswer: ==(a)3 (b)1 (c)2 (d)4==\n• Series regulator: pass transistor in series with the load.", sec=S)
P("The most suitable device for high frequency inversion in SMPS is",
  ["BJT", "IGBT", "MOSFET", "GTO"], 2,
  "The power ==MOSFET== has the fastest switching (no minority-carrier storage), so it suits the tens–hundreds of kHz used in SMPS.\n• IGBT: medium frequency (up to ~20–50 kHz), high power.\n• GTO/thyristor: low frequency, very high power.", sec=S)
P("An inverter fed induction motor can be shifted from motoring to regenerative braking by",
  ["Reverse phase sequence", "Decreasing inverter frequency", "Reducing inverter volume", "Increasing inverter frequency"], 1,
  "Regeneration needs negative slip: the synchronous speed must fall below the rotor speed. This is done by ==decreasing the inverter frequency== (the motor then works as an induction generator and returns energy).\n• Reversing the phase sequence gives plugging, not regeneration.", sec=S)
P("A four quadrant chopper cannot be operated as a",
  ["one quadrant chopper", "cyclo converter", "inverter", "bidirectional rectifier"], 1,
  "A four-quadrant (H-bridge) chopper is a DC–DC/DC–AC converter; it can act as a one-quadrant chopper or as an inverter, but not as a ==cyclo-converter== (AC–AC frequency changer).\n• Cyclo-converter: AC at one frequency → AC at a lower (or higher) frequency directly.", sec=S)
P("In the sinusoidal pulse width modulation scheme, if the zero of the triangle wave coincides with the zero of the reference sinusoid, then the number of pulses per half cycle is",
  ["f_{0}/2f", "(f_{c}/2f) + 1", "2f_{c}/f", "(f_{c}/2f) − 1"], 3,
  "With the zeros coinciding, the pulses at the half-cycle boundaries vanish, so the number of pulses per half cycle = ==(f_{c}/2f) − 1==.\n• Modulation index m_{a} = V_{ref}/V_{carrier}; frequency ratio m_{f} = f_{c}/f.\n• SPWM pushes harmonics up to around m_{f} and its multiples (easy to filter).", sec=S)
P("In a single phase full wave AC voltage regulator, if the firing angle is varied from 0 to 180°, the rms output voltage can be varied from",
  ["V_{s} to 0.25 V_{s}", "V_{s} to 0.5 V_{s}", "V_{s} to 1.5 V_{s}", "V_{s} to 0"], 3,
  "V_{o} = V_{s}√[(1/π)(π − α + sin 2α/2)]: at α = 0, V_{o} = V_{s}; at α = 180°, V_{o} = 0 → ==V_{s} to 0==.\n• Half-wave (one SCR + one diode) controller: only V_{s} to 0.707 V_{s}.", sec=S)

S = "Digital Processors & DSP (Part 2)"
P("The system y(t) = x(t) cos(100πt) is",
  ["Dynamic, linear, time variant, causal and non stable", "Static, linear, time variant, causal and stable", "Static, linear, time invariant, non causal, stable", "Dynamic, nonlinear and time variant, causal and non stable"], 1,
  "Output depends only on the present input → static (and causal). Scaling and adding inputs works → linear. The multiplier cos(100πt) changes with time → time variant. |cos| ≤ 1, so a bounded input gives a bounded output → stable.\nAnswer: ==Static, linear, time variant, causal and stable==\n• Modulators are linear but time-variant systems.", sec=S)
P("The Fourier transform of x(n) = a^{n}u(n) for −1 < a < 1 is",
  ["X(ω) = 1 − ae^{−jω}", "X(ω) = −1/(1 − ae^{−jω})", "X(ω) = a/(1 − ae^{−jω})", "X(ω) = e^{−jω}/(1 − ae^{−jω})"], 1,
  "X(ω) = Σ_{n≥0} (ae^{−jω})^{n} = 1/(1 − ae^{−jω}) (converges because |a| < 1). Option (B) is the intended answer — the booklet prints the numerator with a stray minus sign → ==1/(1 − ae^{−jω})==.\n• Z-transform: a^{n}u(n) ↔ z/(z − a), ROC |z| > |a|.", sec=S)
P("A signal is sampled at the Nyquist rate f_{s} = 2f_{0}. The function can be recovered from its samples only if it is a",
  ["Periodic square wave with fundamental frequency f_{0}", "Periodic sine wave with fundamental frequency f_{0}", "Periodic triangular wave with fundamental frequency f_{0}", "Periodic saw tooth wave with fundamental frequency f_{0}"], 1,
  "f_{s} = 2f_{0} is enough only if the highest frequency present is f_{0}. Square, triangular and sawtooth waves have harmonics above f_{0} → only a ==sine wave of frequency f_{0}== can be recovered.\n• Sampling theorem: f_{s} ≥ 2f_{max}; otherwise aliasing occurs.", sec=S)
P("The number of address lines input to 8259 is",
  ["1", "2", "4", "8"], 0,
  "The 8259 PIC has only ==1== address line (A0), used with RD/WR to select its command words (ICWs and OCWs).\n• 8255 and 8253 have 2 address lines (A1, A0); 8279 has 1 (A0); 8257 has 4 (A0–A3).\n• One 8259 handles 8 interrupts; cascading 1 master + 8 slaves handles 64.", sec=S)
P("RL7–RL0 lines of the 8279 chip refer to",
  ["the data bus", "the outputs that send data for display", "the inputs for sensing a key depression", "the scan lines for keyboard and display"], 2,
  "RL0–RL7 are the return lines — ==inputs for sensing a key depression== (internally pulled up).\n• SL0–SL3: scan lines; OUT A0–A3, B0–B3: display outputs; DB0–DB7: data bus.\n• 8279 has a 16 × 8 display RAM and an 8 × 8 FIFO for keys.", sec=S)
P("Programming the 8253 in mode 3 and loading a count N results in",
  ["Single interrupt signal generation when count becomes zero", "Square wave output with high for N clocks and low for N clocks", "Square wave output with high for N/2 clocks and low for N/2 clocks", "Square wave output with high for (N + 1)/2 clocks and low for (N − 1)/2 clocks"], 3,
  "Mode 3 is the square-wave generator with period N clocks. For an odd N the output is ==high for (N + 1)/2 and low for (N − 1)/2 clocks== (for even N it is N/2 and N/2).\n• Mode 0: interrupt on terminal count; mode 2: rate generator; mode 4/5: software/hardware triggered strobe.", sec=S)

S = "Renewable Energy (Part 2)"
P("A fuel cell, in order to produce electricity, burns",
  ["Helium", "Nitrogen", "Hydrogen", "Lithium"], 2,
  "A fuel cell combines ==hydrogen== with oxygen electrochemically (cold combustion) to give electricity, heat and water.\n• Types: PEMFC, alkaline, phosphoric acid, molten carbonate, solid oxide.", sec=S)
P("Lignite, bituminous and anthracite are different ranks of",
  ["Nuclear fuel", "Coal", "Biogas", "Natural gas"], 1,
  "They are ranks of ==coal==: peat → lignite → sub-bituminous → bituminous → anthracite (rising carbon content and heating value).\n• Neyveli (Tamil Nadu) has India's largest lignite deposits.", sec=S)
P("The power extracted by the wind blades from the upstream wind is",
  ["P = ½C_{P}AρV^{3}", "P = 2C_{P}AρV^{3}", "P = ½C_{P}AρV^{2}", "P = 2C_{P}AρV^{2}"], 0,
  "Wind power = ½ρAV^{3}; the turbine extracts a fraction C_{P} of it → ==P = ½C_{P}ρAV^{3}==.\n• Betz limit: C_{P,max} = 16/27 ≈ 0.593.", sec=S)
P("The cut-out speed of a wind turbine is from",
  ["25 m/s to 40 m/s", "30 m/s to 60 m/s", "40 m/s to 60 m/s", "40 m/s to 80 m/s"], 0,
  "Turbines are shut down at the cut-out speed, typically ==about 25 m/s (25–40 m/s)==, to protect them from damage.\n• Cut-in ≈ 3–5 m/s; rated ≈ 12–15 m/s.", sec=S)
P("Which of the following is not a part of a modern wind turbine?",
  ["Compressor", "Gearbox", "Nacelle", "Yaw drive"], 0,
  "A wind turbine has a rotor, gearbox, generator, nacelle, yaw drive, pitch system and tower — but no ==compressor==.\n• Compressors are part of gas turbines.\n• Yaw drive turns the nacelle to face the wind.", sec=S)
P("The amount of energy available in the wind at any instant is proportional to the ______ of the wind speed.",
  ["Square root", "Square", "Half", "Cube"], 3,
  "Power in the wind P = ½ρAV^{3} ∝ ==cube== of the wind speed.\n• Doubling the wind speed → 8 times the power.", sec=S)
P("In solar radiation, the angle made by the plane surface with the horizontal is called",
  ["Azimuth angle", "Slope", "Zenith angle", "Declination angle"], 1,
  "The ==slope== (tilt angle, β) is the angle between the collector surface and the horizontal.\n• Zenith angle: between the sun's rays and the vertical.\n• Declination: angle of the sun north/south of the equator (±23.45°).\n• Surface azimuth: deviation of the surface normal from due south.", sec=S)
P("The solar constant is",
  ["1.14 W/m^{2}", "1.4 W/m^{2}", "1.4 kW/m^{2}", "1.4 mW/m^{2}"], 2,
  "The solar constant ≈ 1367 W/m^{2} ≈ ==1.4 kW/m^{2}== — radiation received outside the atmosphere on a surface normal to the sun's rays at the mean sun–earth distance.\n• At the ground on a clear day ≈ 1 kW/m^{2} (standard test condition).", sec=S)
P("The NASA standard value for the solar constant is",
  ["1353 Watts/sq.m", "116.5 Watts/sq.m", "13.53 kW/sq.m", "0.116 kW/sq.m"], 0,
  "The NASA (Thekaekara) standard value is ==1353 W/m^{2}==; the later World Radiation Centre value is 1367 W/m^{2}.", sec=S)
P("What is the maximum possible output of a solar array?",
  ["500 W/m^{2}", "250 W/m^{2}", "500 kW/m^{2}", "250 mW/m^{2}"], 1,
  "With about 1000 W/m^{2} of sunlight at the ground and module efficiency up to about 25 %, the best output is about ==250 W/m^{2}==.\n• Typical commercial modules: 15–22 % → 150–220 W/m^{2}.", sec=S)
P("If the angle of incidence into a medium is ≥ the critical angle,",
  ["there will be 100% reflection and 0% refraction", "there will be 0% reflection and 100% refraction", "there will be 50% reflection and 50% refraction", "there will be 25% reflection and 75% refraction"], 0,
  "At or beyond the critical angle, light going from a denser to a rarer medium undergoes total internal reflection → ==100% reflection, 0% refraction==.\n• sin θ_{c} = n_{2}/n_{1}.\n• Used in optical fibres and in trapping light in solar cells.", sec=S)
P("The typical value of the fill factor for a good silicon cell is",
  ["1", "0.8", "0.6", "0.5"], 1,
  "A good silicon cell has a fill factor of about ==0.8== (0.75–0.85). FF = 1 is ideal and impossible.\n• Low FF means high series resistance or low shunt resistance.", sec=S)
P("Fresnel's equations relate",
  ["The magnitude of incident waves and power generated", "The magnitude of incident, reflected and refracted waves", "The magnitude of reflected waves and temperature", "The magnitude of refracted waves and power generated"], 1,
  "Fresnel's equations give the amplitudes of the ==incident, reflected and refracted (transmitted) waves== at a boundary between two media.\n• Normal incidence reflectance R = [(n_{1} − n_{2})/(n_{1} + n_{2})]^{2}; anti-reflection coatings reduce R in solar cells.", sec=S)
