{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "a10def7d-e16d-4cc5-84af-83109595e387",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "from matplotlib.animation import FuncAnimation\n",
    "from IPython.display import HTML"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c33ff702-6a3f-4f6c-b4e0-cd8ebbb974c0",
   "metadata": {},
   "source": [
    "parametros del problema"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "affff8ae-9c7a-4944-ac52-4a879e1756ef",
   "metadata": {},
   "outputs": [],
   "source": [
    "N = 100 #Numero de partículas \n",
    "Ly = 2.0 #Ancho de la caja\n",
    "Lx = 2.0 #largo de la caja\n",
    "dt = 0.05 #intervalo de tiempo\n",
    "k_b = 1.380649e-23 # Constante de Boltzmann (J/K)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d9a4df93-911a-43ec-a95b-dfcfd3f53d5e",
   "metadata": {},
   "source": [
    "Condiciones iniciales "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "943701e7-6675-4c93-a149-e41cb1a9ca37",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Condiciones iniciales para partículas centradas, permitiendo simular que se expande a la derecha\n",
    "x = np.random.uniform(0.05, Lx - 0.05, N)\n",
    "y = np.random.uniform(0.05, Ly - 0.05, N)\n",
    "\n",
    "# Velocidades iniciales aleatorias \n",
    "vx = np.random.uniform(-1.0, 1.0, N)\n",
    "vy = np.random.uniform(-1.0, 1.0, N)\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "59b8f130-4ac0-4169-a2ef-1a00b2ce9f90",
   "metadata": {},
   "source": [
    "Calcula la velocidad promedio para poder poner la condición del Diablillo"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "8ac46e84-ab6a-4987-98b7-ae9c80648d69",
   "metadata": {},
   "outputs": [],
   "source": [
    "v_mag = np.sqrt(vx**2 + vy**2) #Magnitud de la velocidad \n",
    "v_promedio = np.mean(v_mag) #Promedio de la magnitud de la velocidad "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "4d47eeb7-0140-413b-86cd-c3775027fae4",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== Resultados Numéricos ===\n",
      "Número de partículas (N): 100\n",
      "Volumen inicial (Vi): 2.0 m^2\n",
      "Volumen final accesible (Vf): 4.0 m^2\n",
      "Cambio de Entropía teórico ΔS = N k_b ln(Vf/Vi): 9.5699e-22 J/K\n",
      "============================\n"
     ]
    }
   ],
   "source": [
    "#Definimos la figura para la animación  \n",
    "figura, eje = plt.subplots(figsize=(6, 6), dpi=100)\n",
    "eje.set_xlim(0, Lx)\n",
    "eje.set_ylim(0, Ly)\n",
    "eje.axvline(Lx/2, color='red', linestyle='--', label='Diablillo de Maxwell')\n",
    "eje.set_title(\"Simulación del Diablillo de Maxwell\")\n",
    "eje.legend(loc=\"upper right\")\n",
    "#Punto para que empiece la dispersión \n",
    "puntos = eje.scatter(x, y, color='blue', s=15)\n",
    "#Función para actualizar cada frame\n",
    "def actualizar(frame):\n",
    "    global x, y, vx, vy\n",
    "    \n",
    "    # Nuevas posiciones \n",
    "    x_a = x + vx * dt\n",
    "    y_a = y + vy * dt\n",
    "    \n",
    "    velocidades_actuales = np.sqrt(vx**2 + vy**2)\n",
    "    \n",
    "    # ---  Diablillo de Maxwell ---\n",
    "    # Intento de cruce Izquierda -> Derecha\n",
    "    cruzan_der = (x < Lx/2) & (x_a >= Lx/2)  #Si la particula que estaba a la derecha y cuando se actualiza su posición cruzo entonces sucede lo siguiente\n",
    "    # El diablillo solo deja pasar a las partículas más rápidas que el promedio\n",
    "    lentos = cruzan_der & (velocidades_actuales < v_promedio)\n",
    "    vx[lentos] *= -1 # Las lentas rebotan\n",
    "    x_a[lentos] = x[lentos] + vx[lentos]*dt # Recalculamos posición tras rebote\n",
    "    \n",
    "    # Intento de cruce Derecha -> Izquierda\n",
    "    cruzan_izq = (x > Lx/2) & (x_a <= Lx/2)\n",
    "    # El diablillo solo deja pasar a las partículas mas lentas que el promedio\n",
    "    rapidos = cruzan_izq & (velocidades_actuales >= v_promedio)\n",
    "    vx[rapidos] *= -1 # Las rápidas rebotan\n",
    "    x_a[rapidos] = x[rapidos] + vx[rapidos]*dt\n",
    "\n",
    "    # Las partículas rebotan\n",
    "    rebota_i = x_a <= 0\n",
    "    rebota_d = x_a >= Lx\n",
    "    rebota_p = y_a <= 0\n",
    "    rebota_t = y_a >= Ly\n",
    "\n",
    "    vx[rebota_i | rebota_d] *= -1\n",
    "    vy[rebota_p | rebota_t] *= -1\n",
    "\n",
    "    # Actualizamos la posición\n",
    "    x[:] = x_a\n",
    "    y[:] = y_a\n",
    "    \n",
    "    #Actualización de la animación \n",
    "    puntos.set_offsets(np.c_[x, y])\n",
    "    return [puntos]\n",
    "\n",
    "#Hacemos la animación \n",
    "\n",
    "animacion = FuncAnimation(figura, actualizar, frames=300, interval=40, blit=False)\n",
    "plt.close() # Evita que se imprima un gráfico estático duplicado\n",
    "#Calculamos la entropía \n",
    "V_i = (Lx / 2.0) * Ly\n",
    "V_f = Lx * Ly\n",
    "Delta_S = N * k_b * np.log(V_f / V_i)\n",
    "\n",
    "print(\"=== Resultados Numéricos ===\")\n",
    "print(f\"Número de partículas (N): {N}\")\n",
    "print(f\"Volumen inicial (Vi): {V_i} m^2\")\n",
    "print(f\"Volumen final accesible (Vf): {V_f} m^2\")\n",
    "print(f\"Cambio de Entropía teórico ΔS = N k_b ln(Vf/Vi): {Delta_S:.4e} J/K\")\n",
    "print(\"============================\") \n",
    "#HTML(animacion.to_jshtml())\n",
    "#animacion.save('Diablillo_entropia_300.mp4',writer='ffmpeg',fps=60) #Linea para guardar el video"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "1e0be4e9-11de-4493-b504-ca441b188e32",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "=== Resultados Termodinámicos del Diablillo ===\n",
      "Temperatura global promedio (T): 0.6013\n",
      "Temperatura final Izquierda (Fría - T1): 0.2898\n",
      "Temperatura final Derecha (Caliente - T2): 0.8889\n",
      "Cambio de Entropía calculado (ΔS): -12.7162\n",
      "===============================================\n"
     ]
    }
   ],
   "source": [
    "# Considerando un gas ideal sin fricción, la energía total se conserva, \n",
    "#  así que la T global promedio no cambia respecto al inicio.\n",
    "v2_total = vx**2 + vy**2\n",
    "T = np.mean(v2_total) # Temperatura global\n",
    "#Identificamos cada partícula que quedo de un lado u otro\n",
    "lado_izquierdo = x < (Lx / 2)\n",
    "lado_derecho = x >= (Lx / 2)\n",
    "\n",
    "# Se calcula T1 (Lado Izquierdo) y T2 (Lado Derecho)\n",
    "if np.any(lado_izquierdo):\n",
    "    T1 = np.mean(v2_total[lado_izquierdo])\n",
    "else:\n",
    "    T1 = 1e-10 # Un valor casi cero para que no colapse el logaritmo\n",
    "\n",
    "if np.any(lado_derecho):\n",
    "    T2 = np.mean(v2_total[lado_derecho])\n",
    "else:\n",
    "    T2 = 1e-10\n",
    "\n",
    "#Usamos: \n",
    "# ΔS = (3N/2) * log( sqrt(T1*T2) / T )\n",
    "Delta_S = (3 * N / 2) * np.log( np.sqrt(T1 * T2) / T )\n",
    "\n",
    "print(\"\\n=== Resultados Termodinámicos del Diablillo ===\")\n",
    "print(f\"Temperatura global promedio (T): {T:.4f}\")\n",
    "print(f\"Temperatura final Izquierda (Fría - T1): {T1:.4f}\")\n",
    "print(f\"Temperatura final Derecha (Caliente - T2): {T2:.4f}\")\n",
    "print(f\"Cambio de Entropía calculado (ΔS): {Delta_S:.4f}\")\n",
    "print(\"===============================================\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2a08598e-32b1-41c3-9558-bd48b4f5c517",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
