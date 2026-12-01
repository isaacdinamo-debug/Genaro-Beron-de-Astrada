#!/usr/bin/env python3
"""
recorte_plan.py — el mapa de recorte de los dos capítulos (pedido del dueño, 1/12/2026: «muy extensos»).

    python3 animatic-ae/recorte_plan.py      escribe animatic-ae/recorte.json y muestra las sumas

recorte.json lo aplica extraer_datos.py: cada unidad toma su duración nueva (`dur`, 0 = se saca), los
cuadros se reparten el tiempo nuevo con los mismos pesos y las líneas de voz se reubican en proporción
sin pisarse ni cortarse. Los storyboards HTML no cambian: siguen siendo el montaje completo.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

# unidad: (duración nueva en s, qué se recorta y por qué)
CAP1 = {
    1: (13, 'Se acorta la espera antes de la primera voz; la fecha sigue entrando a 0,9 s.'),
    2: (21, 'Silva y Genaro intactos; se quita el plano sostenido después de «Su ejército ya se había deshecho».'),
    3: (18, 'La caída (momento clave) pierde 7 s de plano sostenido sin información nueva; sigue en silencio.'),
    4: (9, 'El cielo y los ojos (clave) se acortan apenas.'),
    5: (11, 'Raccord de los ojos (clave): la voz del narrador entra antes y el plano se cierra al terminarla.'),
    6: (34, 'La chacra: las líneas se acercan entre sí; sale el tramo final del cepillado sin diálogo.'),
    7: (40, 'Muerte del padre (clave): se conservan las cuatro voces y un silencio después; sale el final sostenido antes del negro.'),
    8: (19, 'El entierro: las dos líneas del narrador se acercan; sale el plano final de la marcha.'),
    9: (38, 'Los muebles y el hijastro: se conservan las siete líneas; se acortan las pausas entre ellas.'),
    10: (36, 'La carta de la madre (clave): sale el tramo final de pluma y vela sin voz.'),
    11: (36, 'Madre e hijo: diálogo completo; sale el abrazo sostenido antes del fundido largo.'),
    12: (40, 'El nicho (clave): se acortan el carro y los vecinos al final.'),
    13: (36, 'La vela ante San Sebastián (clave): sigue en silencio, pero 14 s más corta.'),
    14: (18, 'Placa final y las tres voces del narrador; el negro final se mantiene.'),
}

CAP2 = {
    1: (11, 'Apertura (clave): el chasque al galope se acorta.'),
    2: (9, 'La partida que espera: la línea del narrador intacta, menos espera.'),
    3: (6, 'La rienda sujeta: plano sostenido.'),
    4: (9, 'El corte antes del lacre (clave) se mantiene; se acorta la mano en alto.'),
    5: (6, 'Placa del título.'),
    6: (3, '«Meses antes» (clave).'),
    7: (12, 'La soga y el río: sale el final del plano después de la voz.'),
    8: (15.5, 'El mercado (clave): las dos voces enteras, pausas más cortas.'),
    9: (8, 'Raccord con el capítulo 1: los tres cuadros se acortan.'),
    10: (15.6, 'La caja (clave): voces enteras; casi no se toca.'),
    11: (4, 'Contraste 1, la moneda: se mantiene, más seco.'),
    12: (12, 'La ventana: sale el plano final después de «Primero voy a pedir».'),
    13: (6, 'Escasez: se queda como el primer paso de la progresión (cueros, monedas, fila).'),
    14: (15.5, 'Llegada de Leiva (clave): voces enteras.'),
    15: (3, 'La soga se afloja: inserto breve.'),
    16: (14, 'Leiva y Genaro (clave): voces enteras, menos pausa final.'),
    17: (13, 'El congreso: menos plano sostenido del río.'),
    18: (15, 'Leiva pide escribir la carta (clave): voces enteras.'),
    19: (4, 'Genaro apaga la vela: el gesto se ve en 4 s.'),
    20: (3, 'Contraste 2, la luz: inserto breve.'),
    21: (7.5, 'Leiva escribe y lacra la carta.'),
    22: (5.5, 'La entrega al chasque.'),
    23: (3, 'Regreso a la intercepción (clave): bisagra breve.'),
    24: (7, 'La cadena de manos.'),
    25: (7, 'Palermo: el lacre roto y «Constitución».'),
    26: (3, 'Montaje paralelo (clave): el sello de Genaro.'),
    27: (9, 'El salón y la carta que se guarda: el travelling se acorta.'),
    28: (15.5, 'La nota de Buenos Aires: voces enteras.'),
    29: (6, 'La soga suma una vuelta.'),
    30: (6, 'El mapa: la línea del narrador ocupa todo el plano.'),
    31: (12, 'Cullen huye: sale el plano sostenido de la capa olvidada.'),
    32: (7, 'Tercera vuelta de la soga.'),
    33: (4, 'El mapa se cierra.'),
    34: (5, 'Contraste 3, los cueros: segundo paso de la progresión de escasez.'),
    35: (0, 'SE SACA. Repetía la caja con una moneda y la fila, que ya se ven en la unidad 13 y en los insertos de la escena de la soledad.'),
    36: (15, 'Soledad (clave): diálogo intacto; solo se ajusta la pausa final.'),
    37: (12, 'Soledad: diálogo intacto; sale el primer plano sostenido final.'),
    38: (6, 'Soledad: el silencio a tres se mantiene, más breve.'),
    39: (9, 'Soledad: «Si callamos…» intacto.'),
    40: (9, 'Soledad: «Que responda la Legislatura…» intacto.'),
    41: (9, 'Soledad: la salida de Ferré, en silencio.'),
    42: (9, 'Soledad: Genaro solo, en silencio; la cámara se queda 9 s.'),
    43: (7, 'La ventana y el puerto.'),
    44: (9, 'La Legislatura.'),
    45: (11, 'El lacre en la caja: sale el viento sostenido después de la voz.'),
    46: (9, 'La lectura de la respuesta (clave).'),
    47: (13, '1 de diciembre de 1838 (clave).'),
    48: (8, 'La soga se suelta.'),
    49: (12, '«Ahora le toca contestar»: voces enteras.'),
    50: (14, 'Final A (clave): las lanzas en el horizonte.'),
    51: (4, 'Placa «3 · El precio».'),
}


def main():
    out = {'cap1': {str(k): {'dur': v[0], 'por_que': v[1]} for k, v in CAP1.items()},
           'cap2': {str(k): {'dur': v[0], 'por_que': v[1]} for k, v in CAP2.items()}}
    json.dump(out, open(os.path.join(AQUI, 'recorte.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for cap, plan in [('cap1', CAP1), ('cap2', CAP2)]:
        t = sum(v[0] for v in plan.values())
        print(f'{cap}: {t:.1f} s ({int(t // 60)}:{t % 60:04.1f})')


if __name__ == '__main__':
    main()
