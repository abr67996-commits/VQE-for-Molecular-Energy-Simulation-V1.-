import pennylane as qml
from pennylane import numpy as np
import matplotlib.pyplot as plt

# 1. Define a function to calculate energy for a specific distance
def get_h2_energy(distance):
    symbols = ["H", "H"]
    # Coordinates are in Bohr (0.529 Angstroms)
    coordinates = np.array([0.0, 0.0, 0.0, 0.0, 0.0, distance])
    
    # Generate the Hamiltonian and find the number of qubits
    H, qubits = qml.qchem.molecular_hamiltonian(symbols, coordinates)
    electrons = 2
    
    # Define the reference state (Hartree-Fock)
    hf_state = qml.qchem.hf_state(electrons, qubits)
    
    # Define the device (Simulator)
    dev = qml.device("default.qubit", wires=qubits)

    @qml.qnode(dev)
    def circuit(params):
        # Start in the Hartree-Fock state |1100>
        qml.BasisState(hf_state, wires=range(qubits))
        # Use a "Double Excitation" gate - the 'ansatz'
        qml.DoubleExcitation(params[0], wires=[0, 1, 2, 3])
        return qml.expval(H)

    # 2. Run the Optimizer
    opt = qml.GradientDescentOptimizer(stepsize=0.4)
    params = np.array([0.0], requires_grad=True)
    
    energy = 0
    for _ in range(20):
        params, energy = opt.step_and_cost(circuit, params)
    
    return energy

# 3. Loop over various distances (The Experiment)
distances = np.linspace(0.5, 3.0, 10) # From 0.5 to 3.0 Bohr
energies = []

print("Starting molecular scan...")
for d in distances:
    e = get_h2_energy(d)
    energies.append(e)
    print(f"Distance: {d:.2f} Bohr | Energy: {e:.4f} Hartree")

# 4. Plot the results
plt.plot(distances, energies, 'o-', label="VQE Energy")
plt.xlabel("Bond Length (Bohr)")
plt.ylabel("Total Energy (Hartree)")
plt.title("Hydrogen Molecule Dissociation Curve")
plt.legend()
plt.grid()
plt.show()