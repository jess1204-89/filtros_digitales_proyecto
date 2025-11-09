"""
Actividad formativa 3: Implementación y evaluación de filtros digitales
Autor: Jessica Enríquez
Materia: Procesamiento Digital de Señales
"""

import numpy as np
from scipy import signal
import matplotlib.pyplot as plt
import os

# ---------- Configuración ----------
fs = 5000.0   # Frecuencia de muestreo [Hz]
T = 1.5       # Duración [s]
t = np.arange(0, T, 1/fs)

# ---------- Señal de prueba ----------
# tres senoides + ruido
x_clean = (
    0.9*np.sin(2*np.pi*50*t) +     # 50 Hz
    0.7*np.sin(2*np.pi*300*t) +    # 300 Hz
    0.5*np.sin(2*np.pi*1000*t)     # 1000 Hz
)
rng = np.random.default_rng(42)
noise = 0.5 * rng.standard_normal(t.shape)
x = x_clean + noise

# ---------- Funciones auxiliares ----------
def ensure_dir(path="figuras"):
    os.makedirs(path, exist_ok=True)

def mag_spectrum(sig, fs):
    N = len(sig)
    X = np.fft.rfft(sig)
    f = np.fft.rfftfreq(N, d=1/fs)
    mag = np.abs(X) / N
    return f, mag

def plot_and_save(x, y, xlabel, ylabel, title, fname):
    plt.figure()
    plt.plot(x, y)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(fname, dpi=150)
    plt.close()

def plot_time(sig, t, fname, n_samples=None, title="Señal (tiempo)"):
    if n_samples is None:
        n_samples = len(sig)
    plt.figure()
    plt.plot(t[:n_samples], sig[:n_samples])
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Amplitud")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(fname, dpi=150)
    plt.close()

def plot_freqz(b, a, fs, title, fname):
    w, h = signal.freqz(b, a, worN=4096)
    f = w * fs / (2*np.pi)
    H = 20*np.log10(np.maximum(np.abs(h), 1e-12))
    plot_and_save(f, H, "Frecuencia [Hz]", "Magnitud [dB]", title, fname)

# ---------- Diseño de filtros ----------
# IIR Butterworth
b_lp, a_lp = signal.butter(4, 200/(fs/2), btype='low')
b_hp, a_hp = signal.butter(4, 400/(fs/2), btype='high')
b_bp, a_bp = signal.butter(4, [200/(fs/2), 800/(fs/2)], btype='band')

# Chebyshev I
b_cheb, a_cheb = signal.cheby1(4, 1.0, 200/(fs/2), btype='low')

# FIR con ventana Hamming
b_fir = signal.firwin(151, 200/(fs/2), window='hamming')

# ---------- Aplicar filtros ----------
x_lp = signal.filtfilt(b_lp, a_lp, x)
x_hp = signal.filtfilt(b_hp, a_hp, x)
x_bp = signal.filtfilt(b_bp, a_bp, x)
x_cheb = signal.filtfilt(b_cheb, a_cheb, x)
x_fir = signal.filtfilt(b_fir, [1.0], x)

# ---------- Graficar y guardar ----------
ensure_dir("figuras")

# Señal original
plot_time(x, t, "figuras/01_x_ruidosa.png", int(0.05*fs), "Señal original con ruido")
plot_time(x_clean, t, "figuras/02_x_limpia.png", int(0.05*fs), "Señal limpia (sin ruido)")

# Espectro original
f, Xmag = mag_spectrum(x, fs)
plot_and_save(f, Xmag, "Frecuencia [Hz]", "Magnitud", "Espectro de la señal ruidosa", "figuras/03_espectro_ruidosa.png")

# Respuestas en frecuencia
plot_freqz(b_lp, a_lp, fs, "Butterworth Pasa Bajas (200 Hz, orden=4)", "figuras/10_butter_lp.png")
plot_freqz(b_hp, a_hp, fs, "Butterworth Pasa Altas (400 Hz, orden=4)", "figuras/11_butter_hp.png")
plot_freqz(b_bp, a_bp, fs, "Butterworth Pasa Bandas (200–800 Hz, orden=4)", "figuras/12_butter_bp.png")
plot_freqz(b_cheb, a_cheb, fs, "Chebyshev I Pasa Bajas (200 Hz, orden=4, 1 dB)", "figuras/13_cheb_lp.png")
plot_freqz(b_fir, [1.0], fs, "FIR Hamming Pasa Bajas (200 Hz, taps=151)", "figuras/14_fir_lp.png")

# Salidas filtradas
plot_time(x_lp, t, "figuras/20_lp_tiempo.png", int(0.05*fs), "Salida Butterworth Pasa Bajas")
plot_time(x_hp, t, "figuras/21_hp_tiempo.png", int(0.05*fs), "Salida Butterworth Pasa Altas")
plot_time(x_bp, t, "figuras/22_bp_tiempo.png", int(0.05*fs), "Salida Butterworth Pasa Bandas")
plot_time(x_cheb, t, "figuras/23_cheb_tiempo.png", int(0.05*fs), "Salida Chebyshev I Pasa Bajas")
plot_time(x_fir, t, "figuras/24_fir_tiempo.png", int(0.05*fs), "Salida FIR Hamming Pasa Bajas")

# Espectros filtrados
for sig, name, title in [
    (x_lp, "30_lp_espectro.png", "Espectro salida Butterworth Pasa Bajas"),
    (x_hp, "31_hp_espectro.png", "Espectro salida Butterworth Pasa Altas"),
    (x_bp, "32_bp_espectro.png", "Espectro salida Butterworth Pasa Bandas"),
    (x_cheb, "33_cheb_espectro.png", "Espectro salida Chebyshev I Pasa Bajas"),
    (x_fir, "34_fir_espectro.png", "Espectro salida FIR Hamming Pasa Bajas"),
]:
    f, M = mag_spectrum(sig, fs)
    plot_and_save(f, M, "Frecuencia [Hz]", "Magnitud", title, f"figuras/{name}")

print("✅ ¡Listo! Se generaron las gráficas en la carpeta 'figuras'")

