"""
Configuration file for URLLC V2X Edge Computing Simulations
============================================================

This file contains all simulation parameters that MUST match 
Manuscript Table I exactly.

Reference: "Transformer-Based Learning for Joint Resource Allocation 
and Computation Offloading in Vehicular URLLC Edge Networks"
Authors: AlHussein A. Al-Sahati and Houda Chihi
Journal: IET Networks (Submitted)
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass
class SimulationConfig:
    """
    Simulation parameters matching Manuscript Table I.
    
    All parameters are defined according to the manuscript specifications.
    Any changes to these parameters must be reflected in the manuscript.
    """
    
    # =========================================================================
    # Network Topology Parameters
    # =========================================================================
    
    # Number of CUE vehicles (|V_CUE|): 10-15
    N_CUE: int = 12
    N_CUE_RANGE: Tuple[int, int] = (10, 15)
    
    # Number of V2V pairs (|V_V2V|): 5-10
    N_V2V: int = 8
    N_V2V_RANGE: Tuple[int, int] = (5, 10)
    
    # Number of Resource Blocks (|K|): 20-50
    N_RBS: int = 30
    N_RBS_RANGE: Tuple[int, int] = (20, 50)
    
    # =========================================================================
    # Physical Layer Parameters
    # =========================================================================
    
    # RB Bandwidth (B_RB): 180 kHz = 180,000 Hz
    RB_BANDWIDTH: float = 180e3  # Hz
    RB_BANDWIDTH_KHZ: float = 180  # kHz (for display)
    
    # Blocklength (L_block): 100-500 channel uses
    BLOCKLENGTH: int = 300
    BLOCKLENGTH_RANGE: Tuple[int, int] = (100, 500)
    
    # Error probability (ε): 10^-5
    ERROR_PROBABILITY: float = 1e-5
    
    # Maximum transmit power (P_v^max): 23 dBm
    MAX_TX_POWER_DBM: float = 23.0
    MAX_TX_POWER_WATT: float = 0.2  # 23 dBm = 200 mW
    
    # Noise Power Spectral Density (N₀): -174 dBm/Hz
    NOISE_PSD_DBM_HZ: float = -174.0
    NOISE_PSD_WATT_HZ: float = 4e-21  # -174 dBm/Hz in Watts
    
    # =========================================================================
    # Computational Parameters
    # =========================================================================
    
    # Local CPU frequency (f_v): 1-2 GHz
    LOCAL_CPU_FREQ: float = 1.5e9  # Hz
    LOCAL_CPU_FREQ_RANGE: Tuple[float, float] = (1e9, 2e9)  # Hz
    
    # Edge server CPU frequency (f_edge): 10 GHz
    EDGE_CPU_FREQ: float = 10e9  # Hz
    
    # Packet size (L_v): 500 bits
    PACKET_SIZE: int = 500  # bits
    
    # =========================================================================
    # URLLC Reliability Parameters
    # =========================================================================
    
    # Maximum latency (T_max): 1-5 ms
    MAX_LATENCY: float = 3e-3  # seconds (3 ms)
    MAX_LATENCY_RANGE: Tuple[float, float] = (1e-3, 5e-3)  # seconds
    
    # Reliability parameter (δ): 10^-5
    RELIABILITY_DELTA: float = 1e-5
    
    # Hurst parameter (H): 0.6-0.8 (for fractional Brownian motion)
    HURST_PARAMETER: float = 0.7
    HURST_RANGE: Tuple[float, float] = (0.6, 0.8)
    
    # Vehicle weight (w_v): 1 (unweighted sum rate)
    VEHICLE_WEIGHT: float = 1.0
    
    # =========================================================================
    # TLS Model Parameters
    # =========================================================================
    
    # Transformer model dimension
    D_MODEL: int = 256
    
    # Number of attention heads
    N_HEADS: int = 8
    
    # Number of transformer layers
    N_LAYERS: int = 6
    
    # Feed-forward dimension
    D_FF: int = 1024
    
    # =========================================================================
    # Training Parameters
    # =========================================================================
    
    # Number of training instances
    N_TRAIN_INSTANCES: int = 1000
    
    # Batch size
    BATCH_SIZE: int = 64
    
    # Learning rate
    LEARNING_RATE: float = 1e-4
    
    # Number of epochs
    N_EPOCHS: int = 100
    
    # Loss function weights (Equation 40)
    LAMBDA_POWER: float = 0.1      # λ₁
    LAMBDA_ORTHO: float = 0.1      # λ₂
    LAMBDA_LATENCY: float = 0.1    # λ₃
    
    # =========================================================================
    # Simulation Parameters
    # =========================================================================
    
    # Number of Monte Carlo runs
    N_MONTE_CARLO: int = 100
    
    # Confidence interval
    CONFIDENCE_LEVEL: float = 0.95
    
    # Random seed for reproducibility
    RANDOM_SEED: int = 42
    
    # =========================================================================
    # Path Loss Model (3GPP TR 38.901 Urban Macro)
    # =========================================================================
    
    # Carrier frequency (for path loss calculation)
    CARRIER_FREQUENCY: float = 2.1e9  # Hz
    
    # Reference distance
    REFERENCE_DISTANCE: float = 1.0  # meters
    
    # Path loss exponent
    PATH_LOSS_EXPONENT: float = 3.76
    
    # Shadowing standard deviation
    SHADOWING_STD: float = 4.0  # dB
    
    # =========================================================================
    # Channel Coherence Parameters (Additional Equations)
    # =========================================================================
    
    # Vehicle speed for Doppler calculation (Equation 12)
    # f_D = (v × f_c) / c
    VEHICLE_SPEED_RANGE: Tuple[float, float] = (0, 30)  # m/s (0-108 km/h)
    
    # Speed of light
    SPEED_OF_LIGHT: float = 3e8  # m/s
    
    # Thermal noise temperature (Equation 13)
    # σ² = k_B × T × B × NF
    TEMPERATURE: float = 290  # Kelvin
    BOLTZMANN_CONSTANT: float = 1.38e-23  # J/K
    NOISE_FIGURE: float = 7  # dB
    
    def get_noise_power(self) -> float:
        """
        Calculate thermal noise power per RB.
        
        Reference: Equation 13 in manuscript
        σ² = k_B × T × B × NF
        """
        noise_linear = (self.BOLTZMANN_CONSTANT * 
                       self.TEMPERATURE * 
                       self.RB_BANDWIDTH * 
                       10**(self.NOISE_FIGURE/10))
        return noise_linear
    
    def get_channel_coherence_time(self, velocity: float) -> float:
        """
        Calculate channel coherence time.
        
        Reference: Equation 11 in manuscript
        T_c ≈ 0.423 / f_D
        where f_D = (v × f_c) / c
        """
        doppler_freq = (velocity * self.CARRIER_FREQUENCY) / self.SPEED_OF_LIGHT
        coherence_time = 0.423 / doppler_freq if doppler_freq > 0 else float('inf')
        return coherence_time
    
    def get_packet_service_rate(self, rate_bps: float) -> float:
        """
        Calculate packet service rate.
        
        Reference: Equation 12 in manuscript
        μ_v = R_v / L_v (packets/second)
        """
        return rate_bps / self.PACKET_SIZE
    
    def get_queue_waiting_delay(self, arrival_rate: float, 
                                  service_rate: float) -> float:
        """
        Calculate M/D/1 queue waiting delay.
        
        Reference: Equation 17 in manuscript
        T_queue = λ / (2 μ (μ − λ))
        """
        if arrival_rate >= service_rate:
            return float('inf')
        return arrival_rate / (2 * service_rate * (service_rate - arrival_rate))


# Global configuration instance
config = SimulationConfig()


# =============================================================================
# Validation: Ensure parameters match Manuscript Table I
# =============================================================================

def validate_config():
    """Validate that configuration matches manuscript Table I."""
    assert config.N_CUE_RANGE[0] <= config.N_CUE <= config.N_CUE_RANGE[1], \
        f"N_CUE must be in {config.N_CUE_RANGE}"
    assert config.N_V2V_RANGE[0] <= config.N_V2V <= config.N_V2V_RANGE[1], \
        f"N_V2V must be in {config.N_V2V_RANGE}"
    assert config.N_RBS_RANGE[0] <= config.N_RBS <= config.N_RBS_RANGE[1], \
        f"N_RBS must be in {config.N_RBS_RANGE}"
    assert config.RB_BANDWIDTH_KHZ == 180, "RB_BANDWIDTH must be 180 kHz"
    assert config.BLOCKLENGTH_RANGE[0] <= config.BLOCKLENGTH <= config.BLOCKLENGTH_RANGE[1], \
        f"BLOCKLENGTH must be in {config.BLOCKLENGTH_RANGE}"
    assert config.ERROR_PROBABILITY == 1e-5, "ERROR_PROBABILITY must be 10^-5"
    assert config.MAX_TX_POWER_DBM == 23, "MAX_TX_POWER must be 23 dBm"
    assert config.NOISE_PSD_DBM_HZ == -174, "NOISE_PSD must be -174 dBm/Hz"
    assert config.PACKET_SIZE == 500, "PACKET_SIZE must be 500 bits"
    assert config.RELIABILITY_DELTA == 1e-5, "RELIABILITY_DELTA must be 10^-5"
    
    print("✅ Configuration validated - matches Manuscript Table I")


if __name__ == "__main__":
    validate_config()
