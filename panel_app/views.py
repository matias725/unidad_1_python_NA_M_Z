from django.shortcuts import render

def panel_view(request):
    # Datos simulados de los dispositivos
    dispositivos = [
        {'nombre': 'Servidor Principal', 'consumo_actual': 250, 'consumo_maximo': 300},
        {'nombre': 'Sistema de Ventilación', 'consumo_actual': 450, 'consumo_maximo': 400},
        {'nombre': 'Estación de Trabajo A', 'consumo_actual': 120, 'consumo_maximo': 150},
        {'nombre': 'Iluminación Taller', 'consumo_actual': 500, 'consumo_maximo': 550},
        {'nombre': 'Bomba de Agua', 'consumo_actual': 210, 'consumo_maximo': 200},
        {'nombre': 'Router Wi-Fi', 'consumo_actual': 15, 'consumo_maximo': 20},
    ]

    # Procesar datos para determinar el estado de cada dispositivo
    for dispositivo in dispositivos:
        if dispositivo['consumo_actual'] > dispositivo['consumo_maximo']:
            dispositivo['estado'] = 'excedido'
        else:
            dispositivo['estado'] = 'ok'
            
    contexto = {
        'lista_dispositivos': dispositivos
    }
    
    return render(request, 'panel.html', contexto)