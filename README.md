# Actividad formativa 3 — Implementación y evaluación de filtros digitales

**Alumno:** Jessica Enríquez Zamora  
**Materia:** Procesamiento Digital de Señales  
**Herramientas:** Python 3.13, NumPy, SciPy, Matplotlib  

---

## 🎯 Objetivo
Diseñar filtros digitales pasa bajas, pasa altas y pasa bandas, y analizar su efecto sobre una señal con ruido.  
Los resultados permiten evaluar la efectividad de cada filtro en el dominio del tiempo y la frecuencia.

---

## 🧪 Señal de prueba
Suma de tres ondas senoidales (50 Hz, 300 Hz, 1000 Hz) más ruido blanco.  
Se analizan las señales antes y después de aplicar los filtros.

---

## 🧰 Filtros implementados
- **Butterworth:** pasa bajas (200 Hz), pasa altas (400 Hz) y pasa bandas (200–800 Hz)  
- **Chebyshev I:** pasa bajas (200 Hz, rizado 1 dB)  
- **FIR con ventana Hamming:** pasa bajas (200 Hz)

---

## 📊 Resultados principales
| Filtro | Frecuencias conservadas | Observaciones |
|--------|--------------------------|----------------|
| Butterworth LP | 50 Hz | Elimina ruido de alta frecuencia |
| Butterworth HP | 1000 Hz | Resalta componentes de alta frecuencia |
| Butterworth BP | 300 Hz | Aísla frecuencias intermedias |
| Chebyshev LP | 50 Hz | Transición más abrupta con rizado |
| FIR Hamming LP | 50 Hz | Mayor estabilidad y fase lineal |

---

## 📁 Cómo ejecutar el proyecto
```bash
pip install numpy scipy matplotlib
python filtros_digitales.py
