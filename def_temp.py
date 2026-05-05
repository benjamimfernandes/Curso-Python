def vereficar_temperaturo(motor):
    temp_atual = 38
    return temp_atual

status_temp = vereficar_temperaturo("motor_base")

if status_temp > 40:
    print("Alerta: Motor muito quente!")
else:
    print("Temperatura normal.")