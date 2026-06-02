BANCO = {
    "base": [
        {"id":1,  "dim":"Estres",      "txt":"¿Te cuesta relajarte o desconectarte de las obligaciones universitarias?"},
        {"id":2,  "dim":"Ansiedad",    "txt":"¿Has sentido nerviosismo, pánico o palpitaciones sin razón aparente?"},
        {"id":3,  "dim":"Agotamiento", "txt":"¿Te sientes emocionalmente agotado o sin energía al terminar el día académico?"},
        {"id":4,  "dim":"Cinismo",     "txt":"¿Has perdido la motivación o el interés por tus estudios?"},
        {"id":5,  "dim":"Eficacia",    "txt":"¿Dudas de tus capacidades para rendir bien en tus cursos?"},
        {"id":6,  "dim":"Somatico",    "txt":"¿Tienes dolores de cabeza, tensión muscular o malestar físico frecuente por causas académicas?"},
        {"id":7,  "dim":"Estres",      "txt":"¿Sientes que tienes demasiadas tareas o responsabilidades al mismo tiempo?"},
        {"id":8,  "dim":"Ansiedad",    "txt":"¿Evitas entregar trabajos o rendir exámenes por miedo al fracaso?"},
        {"id":9,  "dim":"Agotamiento", "txt":"¿El cansancio al despertar es tan intenso que te cuesta ir a clases?"},
        {"id":10, "dim":"Cinismo",     "txt":"¿Te has preguntado si tu carrera realmente vale el esfuerzo que le dedicas?"},
    ],
    "prof_Estres": [
        {"id":11, "dim":"Estres",      "txt":"¿Pierdes la paciencia o te irritas con facilidad cuando estás bajo presión académica?"},
        {"id":12, "dim":"Estres",      "txt":"¿Tienes dificultades para concentrarte porque tu mente no descansa?"},
        {"id":13, "dim":"Estres",      "txt":"¿Sientes que el tiempo nunca te alcanza para cumplir con tus obligaciones?"},
    ],
    "prof_Ansiedad": [
        {"id":14, "dim":"Ansiedad",    "txt":"¿Te quedas en blanco o paralizado durante exposiciones o evaluaciones?"},
        {"id":15, "dim":"Ansiedad",    "txt":"¿Tienes pensamientos negativos anticipatorios antes de cada examen?"},
        {"id":16, "dim":"Ansiedad",    "txt":"¿Sientes falta de aire o el corazón acelerado cuando piensas en tus responsabilidades?"},
    ],
    "prof_Agotamiento": [
        {"id":17, "dim":"Agotamiento", "txt":"¿Sientes que ya no tienes nada que dar emocionalmente a tus compañeros o profesores?"},
        {"id":18, "dim":"Agotamiento", "txt":"¿Te sientes vacío o indiferente ante situaciones que antes te importaban?"},
    ],
    "prof_Cinismo": [
        {"id":19, "dim":"Cinismo",     "txt":"¿Te describes como alguien decepcionado o desengañado de la vida universitaria?"},
        {"id":20, "dim":"Cinismo",     "txt":"¿Has dejado de participar con compañeros por falta de interés?"},
    ],
    "prof_Eficacia": [
        {"id":21, "dim":"Eficacia",    "txt":"¿Sientes que tus logros académicos son insignificantes o que no valen la pena?"},
        {"id":22, "dim":"Eficacia",    "txt":"¿Comparas negativamente tu rendimiento con el de tus compañeros?"},
    ],
    "prof_Somatico": [
        {"id":23, "dim":"Somatico",    "txt":"¿Tienes problemas para dormir relacionados con el estrés académico?"},
        {"id":24, "dim":"Somatico",    "txt":"¿Has perdido el apetito o comido en exceso por el estrés universitario?"},
        {"id":25, "dim":"Somatico",    "txt":"¿Sientes náuseas, mareos o fatiga física antes de evaluaciones importantes?"},
    ],
}

CONDICIONES = [
    {"nombre": "Cansancio Mental", "clinico": "Nivel de Agotamiento", "desc": "Sensación de quedarte sin energía mental o física debido a las exigencias académicas diarias.", "ids": [3,9,17,18, 4,10,19,20, 5,21,22]},
    {"nombre": "Ansiedad", "clinico": "Nivel de Nerviosismo", "desc": "Preocupación constante, tensión o miedo relacionado con las evaluaciones y entregas de tu carrera.", "ids": [2,8,14,15,16]},
    {"nombre": "Estrés Universitario", "clinico": "Sobrecarga Académica", "desc": "Sentirse abrumado por la acumulación excesiva de tareas, falta de tiempo o presión del ciclo.", "ids": [1,7,11,12,13]},
    {"nombre": "Malestar Físico", "clinico": "Somas corporales", "desc": "Cuando la tensión acumulada se manifiesta en el cuerpo (dolores de cabeza, insomnio o tensión muscular).", "ids": [6,23,24,25]},
    {"nombre": "Inseguridad Académica", "clinico": "Confianza en tus estudios", "desc": "Dudas temporales sobre tu capacidad personal para aprobar las materias o rendir con éxito.", "ids": [5,21,22]},
]