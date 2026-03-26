# Sistema de Turnos Médicos
# Autor: David Carvajal

turno = 1

print("===================================")
print("   SISTEMA DE TURNOS MEDICOS")
print("===================================")

# Verificar afiliación
afiliado = input("¿Está afiliado al sistema de salud? (si/no): ").lower()

if afiliado == "si":
    
    documento = input("¿Tiene documento registrado? (si/no): ").lower()
    
    if documento == "si":
        
        print("\nRegistro de paciente")
        nombre = input("Ingrese su nombre: ")
        cedula = input("Ingrese su cédula: ")
        
        print("\nDatos registrados correctamente")
        
        # Asignar turno
        print("\nSu número de turno es:", turno)
        turno += 1
        
        print("\nTipo de turno:")
        print("1. Caja")
        print("2. Cita médica")
        
        opcion = input("Seleccione una opción (1 o 2): ")
        
        if opcion == "1":
            print("\nTurno asignado a CAJA")
            print("Espere a ser llamado...")
            print("Atención realizada. Gracias", nombre)
        
        elif opcion == "2":
            print("\nTurno asignado para CITA MÉDICA")
            pago = input("¿Desea pagar la cita ahora? (si/no): ").lower()
            
            if pago == "si":
                print("Pago realizado correctamente")
                print("Puede pasar a consulta médica")
            else:
                print("Debe realizar el pago antes de la consulta")
        
        else:
            print("Opción inválida")

    else:
        print("\nNo puede agendar la cita")
        print("Debe registrar su documento primero")

else:
    print("\nNo puede agendar la cita")
    print("Debe estar afiliado al sistema de salud")

print("\nFIN DEL PROGRAMA")