from django.shortcuts import render
from datetime import datetime, date

# Create your views here.
def calcular_cumpleanios(request):
    contexto = {}

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento', '')

        if nombre and fecha_nacimiento_str:
            fecha_nac = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
            hoy = date.today()

            # Validar que la fecha de nacimiento no sea futura
            if fecha_nac > hoy:
                contexto['error'] = 'La fecha de nacimiento no puede ser mayor a la fecha actual.'
                return render(request, 'cumpleanios/index.html', contexto)

            # Calcular edad exacta
            edad = hoy.year - fecha_nac.year
            if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
                edad -= 1

            # Verificar si hoy es su cumpleaños (mismo día y mes)
            es_cumpleanios = (hoy.day == fecha_nac.day) and (hoy.month == fecha_nac.month)

            contexto.update({
                'procesado': True,
                'nombre': nombre,
                'edad': edad,
                'es_cumpleanios': es_cumpleanios,
                # Generar lista descendente desde la edad hasta 0 si cumple años hoy
                'cuenta_regresiva': list(range(edad, -1, -1)) if es_cumpleanios else []
            })

    return render(request, 'cumpleanios/index.html', contexto)