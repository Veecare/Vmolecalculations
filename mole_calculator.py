import streamlit as st
import math
import random

# Page configuration
st.set_page_config(
    page_title="IB Chemistry: Mole Calculations",
    page_icon="🧪",
    layout="wide"
)

# Constants
AVOGADRO_CONSTANT = 6.022e23  # mol⁻¹
MOLAR_VOLUME_STP = 22.4  # L/mol at STP
GAS_CONSTANT = 8.314  # J/(mol·K)

# Relative atomic masses (to 2 decimal places as per IB requirements)
ATOMIC_MASSES = {
    'H': 1.01, 'He': 4.00, 'Li': 6.94, 'Be': 9.01, 'B': 10.81, 'C': 12.01,
    'N': 14.01, 'O': 16.00, 'F': 19.00, 'Ne': 20.18, 'Na': 22.99, 'Mg': 24.31,
    'Al': 26.98, 'Si': 28.09, 'P': 30.97, 'S': 32.07, 'Cl': 35.45, 'Ar': 39.95,
    'K': 39.10, 'Ca': 40.08, 'Fe': 55.85, 'Cu': 63.55, 'Zn': 65.38, 'Br': 79.90,
    'Ag': 107.87, 'I': 126.90, 'Ba': 137.33, 'Pb': 207.20
}

def calculate_mr(formula_dict):
    """Calculate relative formula mass from a dictionary of elements and their counts"""
    mr = 0
    for element, count in formula_dict.items():
        mr += ATOMIC_MASSES[element] * count
    return round(mr, 2)

def main():
    st.title("🧪 IB Chemistry: Mole Calculations")
    st.markdown("### Structure 1.4 & 1.5 - Interactive Problem Solver")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    topic = st.sidebar.selectbox(
        "Select Topic:",
        [
            "1.4.1 - The Mole and Avogadro Constant",
            "1.4.2 - Relative Atomic and Formula Mass",
            "1.4.3 - Molar Mass Relationships",
            "1.4.4 - Empirical and Molecular Formulas",
            "1.4.5 - Molar Concentration",
            "1.4.6 - Avogadro's Law and Gas Volumes",
            "1.5 - Ideal Gas Equations"
        ]
    )
    
    # Display selected topic content
    if topic == "1.4.1 - The Mole and Avogadro Constant":
        topic_1_4_1()
    elif topic == "1.4.2 - Relative Atomic and Formula Mass":
        topic_1_4_2()
    elif topic == "1.4.3 - Molar Mass Relationships":
        topic_1_4_3()
    elif topic == "1.4.4 - Empirical and Molecular Formulas":
        topic_1_4_4()
    elif topic == "1.4.5 - Molar Concentration":
        topic_1_4_5()
    elif topic == "1.4.6 - Avogadro's Law and Gas Volumes":
        topic_1_4_6()
    elif topic == "1.5 - Ideal Gas Equations":
        topic_1_5()

def topic_1_4_1():
    st.header("1.4.1 - The Mole and Avogadro Constant")
    st.write(f"**Avogadro Constant (Nₐ):** {AVOGADRO_CONSTANT:.3e} mol⁻¹")
    st.write("**Key Formula:** Number of particles = n × Nₐ")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** How many molecules are in 0.5 mol of H₂O?")
    with st.expander("Show Solution"):
        molecules = 0.5 * AVOGADRO_CONSTANT
        st.write(f"Number of molecules = 0.5 mol × {AVOGADRO_CONSTANT:.3e} mol⁻¹")
        st.write(f"Number of molecules = {molecules:.3e}")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** How many atoms are in 2.0 mol of CO₂?")
    with st.expander("Show Solution"):
        molecules = 2.0 * AVOGADRO_CONSTANT
        atoms = molecules * 3  # 3 atoms per CO₂ molecule
        st.write(f"Number of CO₂ molecules = 2.0 mol × {AVOGADRO_CONSTANT:.3e} mol⁻¹ = {molecules:.3e}")
        st.write(f"Each CO₂ has 3 atoms (1 C + 2 O)")
        st.write(f"Total atoms = {molecules:.3e} × 3 = {atoms:.3e}")
    
    # Question 3 (Medium)
    st.write("**Question 3:** How many moles of electrons are in 1.5 × 10²³ electrons?")
    with st.expander("Show Solution"):
        electrons = 1.5e23
        moles = electrons / AVOGADRO_CONSTANT
        st.write(f"n = N ÷ Nₐ = {electrons:.1e} ÷ {AVOGADRO_CONSTANT:.3e}")
        st.write(f"n = {moles:.3f} mol")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** A sample contains 3.6 × 10²⁴ atoms of carbon. How many moles of CO₂ could be formed if each carbon atom forms one CO₂ molecule?")
    with st.expander("Show Solution"):
        carbon_atoms = 3.6e24
        moles_carbon = carbon_atoms / AVOGADRO_CONSTANT
        st.write(f"Moles of C atoms = {carbon_atoms:.1e} ÷ {AVOGADRO_CONSTANT:.3e} = {moles_carbon:.1f} mol")
        st.write(f"Since 1 C atom forms 1 CO₂ molecule: {moles_carbon:.1f} mol CO₂ can be formed")
    
    # Question 5 (Hard)
    st.write("**Question 5:** How many oxygen atoms are in 0.75 mol of Ca(OH)₂?")
    with st.expander("Show Solution"):
        moles_compound = 0.75
        o_atoms_per_formula = 2  # 2 OH groups, each with 1 O
        molecules = moles_compound * AVOGADRO_CONSTANT
        oxygen_atoms = molecules * o_atoms_per_formula
        st.write(f"Ca(OH)₂ has 2 oxygen atoms per formula unit")
        st.write(f"Number of Ca(OH)₂ formula units = 0.75 mol × {AVOGADRO_CONSTANT:.3e} mol⁻¹")
        st.write(f"Number of oxygen atoms = {molecules:.3e} × 2 = {oxygen_atoms:.3e}")

def topic_1_4_2():
    st.header("1.4.2 - Relative Atomic and Formula Mass")
    st.write("**Key Concept:** Masses compared relative to ¹²C = 12.00 exactly")
    st.write("**Units:** Aᵣ and Mᵣ are dimensionless (no units)")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** What is the relative formula mass (Mᵣ) of H₂O?")
    with st.expander("Show Solution"):
        h_mass = ATOMIC_MASSES['H']
        o_mass = ATOMIC_MASSES['O']
        mr_h2o = 2 * h_mass + o_mass
        st.write(f"H₂O = 2 × H + 1 × O")
        st.write(f"Mᵣ = 2 × {h_mass} + {o_mass} = {mr_h2o}")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** Calculate the Mᵣ of CaCl₂.")
    with st.expander("Show Solution"):
        ca_mass = ATOMIC_MASSES['Ca']
        cl_mass = ATOMIC_MASSES['Cl']
        mr_cacl2 = ca_mass + 2 * cl_mass
        st.write(f"CaCl₂ = 1 × Ca + 2 × Cl")
        st.write(f"Mᵣ = {ca_mass} + 2 × {cl_mass} = {mr_cacl2}")
    
    # Question 3 (Medium)
    st.write("**Question 3:** What is the Mᵣ of Mg(OH)₂?")
    with st.expander("Show Solution"):
        mg_mass = ATOMIC_MASSES['Mg']
        o_mass = ATOMIC_MASSES['O']
        h_mass = ATOMIC_MASSES['H']
        mr_mgoh2 = mg_mass + 2 * (o_mass + h_mass)
        st.write(f"Mg(OH)₂ = 1 × Mg + 2 × (O + H)")
        st.write(f"Mᵣ = {mg_mass} + 2 × ({o_mass} + {h_mass})")
        st.write(f"Mᵣ = {mg_mass} + 2 × {o_mass + h_mass} = {mr_mgoh2}")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** Calculate the Mᵣ of Al₂(SO₄)₃.")
    with st.expander("Show Solution"):
        al_mass = ATOMIC_MASSES['Al']
        s_mass = ATOMIC_MASSES['S']
        o_mass = ATOMIC_MASSES['O']
        mr_al2so43 = 2 * al_mass + 3 * (s_mass + 4 * o_mass)
        st.write(f"Al₂(SO₄)₃ = 2 × Al + 3 × (S + 4 × O)")
        st.write(f"Mᵣ = 2 × {al_mass} + 3 × ({s_mass} + 4 × {o_mass})")
        st.write(f"Mᵣ = {2 * al_mass} + 3 × {s_mass + 4 * o_mass}")
        st.write(f"Mᵣ = {2 * al_mass} + {3 * (s_mass + 4 * o_mass)} = {mr_al2so43}")
    
    # Question 5 (Hard)
    st.write("**Question 5:** A compound has the formula Ca₃(PO₄)₂. Calculate its Mᵣ.")
    with st.expander("Show Solution"):
        ca_mass = ATOMIC_MASSES['Ca']
        p_mass = ATOMIC_MASSES['P']
        o_mass = ATOMIC_MASSES['O']
        mr_ca3po42 = 3 * ca_mass + 2 * (p_mass + 4 * o_mass)
        st.write(f"Ca₃(PO₄)₂ = 3 × Ca + 2 × (P + 4 × O)")
        st.write(f"Mᵣ = 3 × {ca_mass} + 2 × ({p_mass} + 4 × {o_mass})")
        st.write(f"Mᵣ = {3 * ca_mass} + 2 × {p_mass + 4 * o_mass}")
        st.write(f"Mᵣ = {3 * ca_mass} + {2 * (p_mass + 4 * o_mass)} = {mr_ca3po42}")

def topic_1_4_3():
    st.header("1.4.3 - Molar Mass Relationships")
    st.write("**Key Formula:** n = m/M")
    st.write("where n = moles, m = mass (g), M = molar mass (g mol⁻¹)")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** How many moles are in 36.0 g of H₂O?")
    with st.expander("Show Solution"):
        mass = 36.0
        mr_h2o = 2 * ATOMIC_MASSES['H'] + ATOMIC_MASSES['O']
        moles = mass / mr_h2o
        st.write(f"Mᵣ of H₂O = {mr_h2o} g mol⁻¹")
        st.write(f"n = m/M = {mass} g ÷ {mr_h2o} g mol⁻¹ = {moles:.2f} mol")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** What is the mass of 0.25 mol of NaCl?")
    with st.expander("Show Solution"):
        moles = 0.25
        mr_nacl = ATOMIC_MASSES['Na'] + ATOMIC_MASSES['Cl']
        mass = moles * mr_nacl
        st.write(f"Mᵣ of NaCl = {ATOMIC_MASSES['Na']} + {ATOMIC_MASSES['Cl']} = {mr_nacl} g mol⁻¹")
        st.write(f"m = n × M = {moles} mol × {mr_nacl} g mol⁻¹ = {mass:.2f} g")
    
    # Question 3 (Medium)
    st.write("**Question 3:** How many molecules are in 8.8 g of CO₂?")
    with st.expander("Show Solution"):
        mass = 8.8
        mr_co2 = ATOMIC_MASSES['C'] + 2 * ATOMIC_MASSES['O']
        moles = mass / mr_co2
        molecules = moles * AVOGADRO_CONSTANT
        st.write(f"Mᵣ of CO₂ = {ATOMIC_MASSES['C']} + 2 × {ATOMIC_MASSES['O']} = {mr_co2} g mol⁻¹")
        st.write(f"n = {mass} g ÷ {mr_co2} g mol⁻¹ = {moles:.3f} mol")
        st.write(f"Number of molecules = {moles:.3f} mol × {AVOGADRO_CONSTANT:.3e} mol⁻¹ = {molecules:.3e}")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** What mass of CuSO₄·5H₂O contains 2.4 × 10²³ copper atoms?")
    with st.expander("Show Solution"):
        cu_atoms = 2.4e23
        moles_cu = cu_atoms / AVOGADRO_CONSTANT
        # CuSO₄·5H₂O has 1 Cu atom per formula unit
        moles_compound = moles_cu
        mr_cuso4_5h2o = ATOMIC_MASSES['Cu'] + ATOMIC_MASSES['S'] + 4 * ATOMIC_MASSES['O'] + 5 * (2 * ATOMIC_MASSES['H'] + ATOMIC_MASSES['O'])
        mass = moles_compound * mr_cuso4_5h2o
        st.write(f"Moles of Cu atoms = {cu_atoms:.1e} ÷ {AVOGADRO_CONSTANT:.3e} = {moles_cu:.3f} mol")
        st.write(f"Since each CuSO₄·5H₂O has 1 Cu atom: {moles_cu:.3f} mol of compound needed")
        st.write(f"Mᵣ of CuSO₄·5H₂O = {mr_cuso4_5h2o:.1f} g mol⁻¹")
        st.write(f"Mass = {moles_cu:.3f} mol × {mr_cuso4_5h2o:.1f} g mol⁻¹ = {mass:.1f} g")
    
    # Question 5 (Hard)
    st.write("**Question 5:** A sample of Fe₂O₃ contains 4.2 g of iron. What is the total mass of the sample?")
    with st.expander("Show Solution"):
        fe_mass_in_sample = 4.2
        fe_atomic_mass = ATOMIC_MASSES['Fe']
        moles_fe = fe_mass_in_sample / fe_atomic_mass
        # Fe₂O₃ has 2 Fe atoms per formula unit
        moles_fe2o3 = moles_fe / 2
        mr_fe2o3 = 2 * ATOMIC_MASSES['Fe'] + 3 * ATOMIC_MASSES['O']
        total_mass = moles_fe2o3 * mr_fe2o3
        st.write(f"Moles of Fe = {fe_mass_in_sample} g ÷ {fe_atomic_mass} g mol⁻¹ = {moles_fe:.3f} mol")
        st.write(f"Fe₂O₃ has 2 Fe atoms per formula unit")
        st.write(f"Moles of Fe₂O₃ = {moles_fe:.3f} mol Fe ÷ 2 = {moles_fe2o3:.3f} mol")
        st.write(f"Mᵣ of Fe₂O₃ = 2 × {ATOMIC_MASSES['Fe']} + 3 × {ATOMIC_MASSES['O']} = {mr_fe2o3:.2f} g mol⁻¹")
        st.write(f"Total mass = {moles_fe2o3:.3f} mol × {mr_fe2o3:.2f} g mol⁻¹ = {total_mass:.1f} g")

def topic_1_4_4():
    st.header("1.4.4 - Empirical and Molecular Formulas")
    st.write("**Empirical Formula:** Simplest whole number ratio of atoms")
    st.write("**Molecular Formula:** Actual number of atoms in a molecule")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** A compound contains 40.0% C, 6.7% H, and 53.3% O by mass. Find the empirical formula.")
    with st.expander("Show Solution"):
        st.write("Assume 100 g of compound:")
        st.write("C: 40.0 g ÷ 12.01 g mol⁻¹ = 3.33 mol")
        st.write("H: 6.7 g ÷ 1.01 g mol⁻¹ = 6.63 mol")
        st.write("O: 53.3 g ÷ 16.00 g mol⁻¹ = 3.33 mol")
        st.write("Divide by smallest (3.33):")
        st.write("C: 3.33 ÷ 3.33 = 1")
        st.write("H: 6.63 ÷ 3.33 = 2")
        st.write("O: 3.33 ÷ 3.33 = 1")
        st.write("**Empirical formula: CH₂O**")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** The empirical formula of a compound is CH₂O and its molar mass is 180 g mol⁻¹. Find the molecular formula.")
    with st.expander("Show Solution"):
        empirical_mass = ATOMIC_MASSES['C'] + 2 * ATOMIC_MASSES['H'] + ATOMIC_MASSES['O']
        molecular_mass = 180
        multiplier = molecular_mass / empirical_mass
        st.write(f"Empirical formula mass = {ATOMIC_MASSES['C']} + 2({ATOMIC_MASSES['H']}) + {ATOMIC_MASSES['O']} = {empirical_mass} g mol⁻¹")
        st.write(f"n = Molecular mass ÷ Empirical mass = {molecular_mass} ÷ {empirical_mass} = {multiplier:.0f}")
        st.write(f"Molecular formula = (CH₂O) × {multiplier:.0f} = **C₆H₁₂O₆**")
    
    # Question 3 (Medium)
    st.write("**Question 3:** A hydrocarbon contains 85.7% C and 14.3% H. Find the empirical formula.")
    with st.expander("Show Solution"):
        st.write("Assume 100 g of compound:")
        c_moles = 85.7 / ATOMIC_MASSES['C']
        h_moles = 14.3 / ATOMIC_MASSES['H']
        st.write(f"C: 85.7 g ÷ {ATOMIC_MASSES['C']} g mol⁻¹ = {c_moles:.2f} mol")
        st.write(f"H: 14.3 g ÷ {ATOMIC_MASSES['H']} g mol⁻¹ = {h_moles:.1f} mol")
        ratio_h = h_moles / c_moles
        st.write(f"Divide by smallest ({c_moles:.2f}):")
        st.write(f"C: {c_moles:.2f} ÷ {c_moles:.2f} = 1")
        st.write(f"H: {h_moles:.1f} ÷ {c_moles:.2f} = {ratio_h:.0f}")
        st.write("**Empirical formula: CH₂**")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** A compound of nitrogen and oxygen contains 30.4% N. Find the empirical formula.")
    with st.expander("Show Solution"):
        n_percent = 30.4
        o_percent = 100 - n_percent
        n_moles = n_percent / ATOMIC_MASSES['N']
        o_moles = o_percent / ATOMIC_MASSES['O']
        st.write(f"N: {n_percent}% → {n_percent} g ÷ {ATOMIC_MASSES['N']} g mol⁻¹ = {n_moles:.3f} mol")
        st.write(f"O: {o_percent}% → {o_percent} g ÷ {ATOMIC_MASSES['O']} g mol⁻¹ = {o_moles:.3f} mol")
        ratio_o = o_moles / n_moles
        st.write(f"Divide by smallest ({n_moles:.3f}):")
        st.write(f"N: {n_moles:.3f} ÷ {n_moles:.3f} = 1")
        st.write(f"O: {o_moles:.3f} ÷ {n_moles:.3f} = {ratio_o:.1f}")
        st.write("**Empirical formula: NO₂**")
    
    # Question 5 (Hard)
    st.write("**Question 5:** A compound has the empirical formula C₂H₄O and a molecular mass of 176 g mol⁻¹. What is the molecular formula?")
    with st.expander("Show Solution"):
        empirical_mass = 2 * ATOMIC_MASSES['C'] + 4 * ATOMIC_MASSES['H'] + ATOMIC_MASSES['O']
        molecular_mass = 176
        multiplier = molecular_mass / empirical_mass
        st.write(f"Empirical formula mass = 2({ATOMIC_MASSES['C']}) + 4({ATOMIC_MASSES['H']}) + {ATOMIC_MASSES['O']}")
        st.write(f"= {2 * ATOMIC_MASSES['C']} + {4 * ATOMIC_MASSES['H']} + {ATOMIC_MASSES['O']} = {empirical_mass} g mol⁻¹")
        st.write(f"n = {molecular_mass} ÷ {empirical_mass} = {multiplier:.0f}")
        st.write(f"Molecular formula = (C₂H₄O) × {multiplier:.0f} = **C₈H₁₆O₄**")

def topic_1_4_5():
    st.header("1.4.5 - Molar Concentration")
    st.write("**Key Formula:** [X] = n/V or n = CV")
    st.write("**Units:** mol dm⁻³ (molarity), g dm⁻³")
    st.write("**Note:** Square brackets [X] represent molar concentration")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** What is the concentration of a solution containing 0.5 mol NaCl in 2.0 dm³?")
    with st.expander("Show Solution"):
        moles = 0.5
        volume = 2.0
        concentration = moles / volume
        st.write(f"[NaCl] = n/V = {moles} mol ÷ {volume} dm³ = {concentration} mol dm⁻³")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** How many moles of HCl are in 250 cm³ of 0.1 mol dm⁻³ HCl?")
    with st.expander("Show Solution"):
        concentration = 0.1
        volume_cm3 = 250
        volume_dm3 = volume_cm3 / 1000
        moles = concentration * volume_dm3
        st.write(f"V = {volume_cm3} cm³ = {volume_cm3}/1000 = {volume_dm3} dm³")
        st.write(f"n = CV = {concentration} mol dm⁻³ × {volume_dm3} dm³ = {moles} mol")
    
    # Question 3 (Medium)
    st.write("**Question 3:** What volume of 0.2 mol dm⁻³ KOH contains 0.08 mol KOH?")
    with st.expander("Show Solution"):
        concentration = 0.2
        moles = 0.08
        volume = moles / concentration
        st.write(f"V = n/C = {moles} mol ÷ {concentration} mol dm⁻³ = {volume} dm³")
        st.write(f"Volume = {volume} dm³ = {volume * 1000} cm³")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** Calculate the concentration in g dm⁻³ of a solution containing 5.85 g NaCl in 500 cm³.")
    with st.expander("Show Solution"):
        mass = 5.85
        volume_cm3 = 500
        volume_dm3 = volume_cm3 / 1000
        concentration_g = mass / volume_dm3
        mr_nacl = ATOMIC_MASSES['Na'] + ATOMIC_MASSES['Cl']
        moles = mass / mr_nacl
        concentration_mol = moles / volume_dm3
        st.write(f"Volume = {volume_cm3} cm³ = {volume_dm3} dm³")
        st.write(f"Concentration = {mass} g ÷ {volume_dm3} dm³ = {concentration_g} g dm⁻³")
        st.write(f"For mol dm⁻³: Mᵣ of NaCl = {mr_nacl} g mol⁻¹")
        st.write(f"n = {mass} g ÷ {mr_nacl} g mol⁻¹ = {moles:.3f} mol")
        st.write(f"[NaCl] = {moles:.3f} mol ÷ {volume_dm3} dm³ = {concentration_mol:.2f} mol dm⁻³")
    
    # Question 5 (Hard)
    st.write("**Question 5:** A student prepares a serial dilution by taking 25.0 cm³ of 0.8 mol dm⁻³ solution and diluting to 100 cm³. What is the new concentration?")
    with st.expander("Show Solution"):
        c1 = 0.8
        v1 = 25.0
        v2 = 100.0
        c2 = (c1 * v1) / v2
        st.write("For dilutions: C₁V₁ = C₂V₂")
        st.write(f"C₂ = (C₁ × V₁) ÷ V₂")
        st.write(f"C₂ = ({c1} mol dm⁻³ × {v1} cm³) ÷ {v2} cm³")
        st.write(f"C₂ = {c1 * v1} ÷ {v2} = {c2} mol dm⁻³")

def topic_1_4_6():
    st.header("1.4.6 - Avogadro's Law and Gas Volumes")
    st.write("**Avogadro's Law:** Equal volumes of gases at same T & P contain equal numbers of molecules")
    st.write(f"**Molar Volume at STP:** {MOLAR_VOLUME_STP} L mol⁻¹")
    st.write("**Key Formula:** V = n × Vₘ")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** What volume does 2.0 mol of any gas occupy at STP?")
    with st.expander("Show Solution"):
        moles = 2.0
        volume = moles * MOLAR_VOLUME_STP
        st.write(f"V = n × Vₘ = {moles} mol × {MOLAR_VOLUME_STP} L mol⁻¹ = {volume} L")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** How many moles of CO₂ are in 11.2 L at STP?")
    with st.expander("Show Solution"):
        volume = 11.2
        moles = volume / MOLAR_VOLUME_STP
        st.write(f"n = V ÷ Vₘ = {volume} L ÷ {MOLAR_VOLUME_STP} L mol⁻¹ = {moles} mol")
    
    # Question 3 (Medium)
    st.write("**Question 3:** What volume of O₂ gas at STP is needed to react with 1.5 mol of C according to: C + O₂ → CO₂?")
    with st.expander("Show Solution"):
        moles_c = 1.5
        # From balanced equation: 1 mol C requires 1 mol O₂
        moles_o2 = moles_c
        volume_o2 = moles_o2 * MOLAR_VOLUME_STP
        st.write("Balanced equation: C + O₂ → CO₂")
        st.write("Mole ratio: 1 mol C : 1 mol O₂")
        st.write(f"Moles O₂ needed = {moles_c} mol")
        st.write(f"Volume O₂ = {moles_o2} mol × {MOLAR_VOLUME_STP} L mol⁻¹ = {volume_o2} L")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** In the reaction 2H₂ + O₂ → 2H₂O, what volume of H₂ at STP reacts with 5.6 L of O₂?")
    with st.expander("Show Solution"):
        volume_o2 = 5.6
        moles_o2 = volume_o2 / MOLAR_VOLUME_STP
        # From balanced equation: 2 mol H₂ : 1 mol O₂
        moles_h2 = 2 * moles_o2
        volume_h2 = moles_h2 * MOLAR_VOLUME_STP
        st.write("Balanced equation: 2H₂ + O₂ → 2H₂O")
        st.write(f"Moles O₂ = {volume_o2} L ÷ {MOLAR_VOLUME_STP} L mol⁻¹ = {moles_o2} mol")
        st.write("Mole ratio: 2 mol H₂ : 1 mol O₂")
        st.write(f"Moles H₂ needed = 2 × {moles_o2} mol = {moles_h2} mol")
        st.write(f"Volume H₂ = {moles_h2} mol × {MOLAR_VOLUME_STP} L mol⁻¹ = {volume_h2} L")
    
    # Question 5 (Hard)
    st.write("**Question 5:** In the combustion of propane (C₃H₈ + 5O₂ → 3CO₂ + 4H₂O), what total volume of products is formed when 2.24 L of propane burns completely at STP?")
    with st.expander("Show Solution"):
        volume_c3h8 = 2.24
        moles_c3h8 = volume_c3h8 / MOLAR_VOLUME_STP
        # From balanced equation: 1 mol C₃H₈ produces 3 mol CO₂ + 4 mol H₂O = 7 mol products
        moles_products = 7 * moles_c3h8
        volume_products = moles_products * MOLAR_VOLUME_STP
        st.write("Balanced equation: C₃H₈ + 5O₂ → 3CO₂ + 4H₂O")
        st.write(f"Moles C₃H₈ = {volume_c3h8} L ÷ {MOLAR_VOLUME_STP} L mol⁻¹ = {moles_c3h8} mol")
        st.write("Products per mol C₃H₈: 3 mol CO₂ + 4 mol H₂O = 7 mol total")
        st.write(f"Total moles products = 7 × {moles_c3h8} mol = {moles_products} mol")
        st.write(f"Total volume products = {moles_products} mol × {MOLAR_VOLUME_STP} L mol⁻¹ = {volume_products} L")

def topic_1_5():
    st.header("1.5 - Ideal Gas Equations")
    st.write("**Ideal Gas Equation:** PV = nRT")
    st.write("**Combined Gas Law:** P₁V₁/T₁ = P₂V₂/T₂")
    st.write(f"**Gas Constant (R):** {GAS_CONSTANT} J mol⁻¹ K⁻¹")
    st.write("**Units:** P in Pa, V in m³, T in K")
    
    st.subheader("Practice Questions")
    
    # Question 1 (Easy)
    st.write("**Question 1:** Calculate the volume of 1.0 mol of gas at 101,325 Pa and 273 K.")
    with st.expander("Show Solution"):
        n = 1.0
        P = 101325
        T = 273
        V = (n * GAS_CONSTANT * T) / P
        st.write("Using PV = nRT, rearranged to V = nRT/P")
        st.write(f"V = ({n} mol × {GAS_CONSTANT} J mol⁻¹ K⁻¹ × {T} K) ÷ {P} Pa")
        st.write(f"V = {n * GAS_CONSTANT * T} ÷ {P} = {V:.3f} m³")
        st.write(f"V = {V * 1000:.1f} L")
    
    # Question 2 (Easy-Medium)
    st.write("**Question 2:** A gas occupies 2.0 L at 300 K. What volume will it occupy at 450 K (constant pressure)?")
    with st.expander("Show Solution"):
        V1 = 2.0
        T1 = 300
        T2 = 450
        V2 = (V1 * T2) / T1
        st.write("At constant pressure: V₁/T₁ = V₂/T₂")
        st.write(f"V₂ = (V₁ × T₂) ÷ T₁")
        st.write(f"V₂ = ({V1} L × {T2} K) ÷ {T1} K = {V2} L")
    
    # Question 3 (Medium)
    st.write("**Question 3:** Calculate the pressure exerted by 0.5 mol of gas in a 10.0 L container at 25°C.")
    with st.expander("Show Solution"):
        n = 0.5
        V = 10.0 / 1000  # Convert L to m³
        T = 25 + 273.15  # Convert °C to K
        P = (n * GAS_CONSTANT * T) / V
        st.write(f"T = 25°C + 273.15 = {T} K")
        st.write(f"V = 10.0 L = {V} m³")
        st.write("Using PV = nRT, rearranged to P = nRT/V")
        st.write(f"P = ({n} mol × {GAS_CONSTANT} J mol⁻¹ K⁻¹ × {T} K) ÷ {V} m³")
        st.write(f"P = {n * GAS_CONSTANT * T:.0f} ÷ {V} = {P:.0f} Pa")
        st.write(f"P = {P / 1000:.1f} kPa")
    
    # Question 4 (Medium-Hard)
    st.write("**Question 4:** A gas at 2.0 atm and 300 K is compressed to half its volume. If the temperature rises to 450 K, what is the final pressure?")
    with st.expander("Show Solution"):
        P1 = 2.0 * 101325  # Convert atm to Pa
        T1 = 300
        T2 = 450
        V2_ratio = 0.5  # V₂ = 0.5V₁
        P2 = (P1 * T2) / (T1 * V2_ratio)
        P2_atm = P2 / 101325
        st.write("Using combined gas law: P₁V₁/T₁ = P₂V₂/T₂")
        st.write(f"Given: V₂ = 0.5V₁")
        st.write(f"P₂ = (P₁ × T₂) ÷ (T₁ × V₂/V₁)")
        st.write(f"P₂ = ({P1/101325} atm × {T2} K) ÷ ({T1} K × 0.5)")
        st.write(f"P₂ = {P2_atm:.1f} atm")
    
    # Question 5 (Hard)
    st.write("**Question 5:** Calculate the density of CO₂ gas at 25°C and 1.5 atm pressure.")
    with st.expander("Show Solution"):
        T = 25 + 273.15
        P = 1.5 * 101325
        mr_co2 = ATOMIC_MASSES['C'] + 2 * ATOMIC_MASSES['O']
        M = mr_co2 / 1000  # Convert g/mol to kg/mol
        density = (P * M) / (GAS_CONSTANT * T)
        st.write("From PV = nRT and n = m/M, we get: PV = (m/M)RT")
        st.write("Rearranging: density (ρ = m/V) = PM/RT")
        st.write(f"Molar mass of CO₂ = {mr_co2} g mol⁻¹ = {M} kg mol⁻¹")
        st.write(f"T = 25°C = {T} K")
        st.write(f"P = 1.5 atm = {P} Pa")
        st.write(f"ρ = ({P} Pa × {M} kg mol⁻¹) ÷ ({GAS_CONSTANT} J mol⁻¹ K⁻¹ × {T} K)")
        st.write(f"ρ = {P * M:.0f} ÷ {GAS_CONSTANT * T:.0f} = {density:.2f} kg m⁻³")
        st.write(f"ρ = {density * 1000:.1f} g L⁻¹")

if __name__ == "__main__":
    main()