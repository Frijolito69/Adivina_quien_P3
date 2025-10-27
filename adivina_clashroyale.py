# adivina_clashroyale.py
# Simulador "Adivina Quién - Clash Royale" 

import tkinter as tk                                     # importo tkinter para la interfaz gráfica
from tkinter import simpledialog, messagebox             # importo cuadros de diálogo y mensajes
import json                                             # importo json para guardar/cargar conocimiento
import os                                               # importo os para verificar existencia de archivos

ARCHIVO_CONOCIMIENTO = "conocimiento.json"              # nombre del archivo donde se guardará el árbol

# Función para cargar el conocimiento desde el archivo JSON si existe,
# o devolver el árbol base (5 niveles) si no existe.
def cargar_conocimiento():
    if os.path.exists(ARCHIVO_CONOCIMIENTO):            # si el archivo existe...
        with open(ARCHIVO_CONOCIMIENTO, "r", encoding="utf-8") as f:  # abro el archivo en modo lectura
            return json.load(f)                         # retorno el contenido  como diccionario
    else:
        # Árbol base de 5 niveles (cada hoja contiene UNA carta=
        # Nivel 1: tropa / hechizo / estructura
        return {
            "pregunta": "¿Tu carta es tropa, hechizo o estructura?",
            "opciones": {
                "tropa": {
                    "pregunta": "¿Ataca cuerpo a cuerpo o a distancia?",
                    "opciones": {
                        "cuerpo a cuerpo": {
                            "pregunta": "¿Es tanque o atacante?",
                            "opciones": {
                                "tanque": {
                                    "pregunta": "¿Es lento o rápido?",
                                    "opciones": {
                                        "lento": {
                                            "pregunta": "¿Su rol principal es absorber daño?",
                                            "opciones": {
                                                "si": "Gigante",          # Nivel 5: Gigante
                                                "no": "Barril_de_duendes" 
                                            }
                                        },
                                        "rapido": {
                                            "pregunta": "¿Tiene ataque de alto daño por golpe?",
                                            "opciones": {
                                                "si": "Mini_Pekka",       # Nivel 5: Mini Pekka
                                                "no": "Caballero"         # Nivel 5: Caballero
                                            }
                                        }
                                    }
                                },
                                "atacante": {
                                    "pregunta": "¿Carga antes de golpear (tiene carga)?",
                                    "opciones": {
                                        "si": {
                                            "pregunta": "¿Es una carga con salto o frontal?",
                                            "opciones": {
                                                "frontal": "Principe",    # Nivel 5: Príncipe
                                                "salto": "Megacaballero" # ejemplo
                                            }
                                        },
                                        "no": {
                                            "pregunta": "¿Ataca a varias unidades o solo a una?",
                                            "opciones": {
                                                "varias": "Valquiria",    # Nivel 5: Valquiria (golpe área)
                                                "una": "P.E.K.K.A"       # Nivel 5: P.E.K.K.A
                                            }
                                        }
                                    }
                                }
                            }
                        },
                        "a distancia": {
                            "pregunta": "¿Hace daño en área o a un objetivo?",
                            "opciones": {
                                "area": {
                                    "pregunta": "¿Ataca también a unidades aéreas?",
                                    "opciones": {
                                        "si": "Mago",            # Nivel 5: Mago (área, aire/tierra)
                                        "no": "Bombardero"       # Nivel 5: Bombardero (área solo tierra)
                                    }
                                },
                                "un objetivo": {
                                    "pregunta": "¿Tiene alto alcance pero baja vida?",
                                    "opciones": {
                                        "si": "Mosquetera",       # Nivel 5: Mosquetera
                                        "no": "Arquera"           # Nivel 5: Arquera
                                    }
                                }
                            }
                        }
                    }
                },
                "hechizo": {
                    "pregunta": "¿Es de daño directo, daño en área o apoyo?",
                    "opciones": {
                        "directo": {
                            "pregunta": "¿Es de alto coste o bajo coste?",
                            "opciones": {
                                "alto": "Cohete",           # Nivel 5: Cohete (daño directo alto)
                                "bajo": "Flechas"           # Nivel 5: Flechas (daño directo bajo)
                            }
                        },
                        "area": {
                            "pregunta": "¿Hace daño instantáneo o daño prolongado?",
                            "opciones": {
                                "instantaneo": "Bola_de_Fuego",  # Nivel 5: Bola de Fuego
                                "prolongado": "Veneno"           # Nivel 5: Veneno (daño con el tiempo)
                            }
                        },
                        "apoyo": {
                            "pregunta": "¿Aumenta atributos o controla enemigos?",
                            "opciones": {
                                "aumenta": "Furia",         # Nivel 5: Furia (buff)
                                "controla": "Tornado"      # Nivel 5: Tornado (control)
                            }
                        }
                    }
                },
                "estructura": {
                    "pregunta": "¿La estructura defiende o genera tropas?",
                    "opciones": {
                        "defiende": {
                            "pregunta": "¿Hace daño continuo o ráfaga?",
                            "opciones": {
                                "continuo": {
                                    "pregunta": "¿Afecta a una sola unidad o varias?",
                                    "opciones": {
                                        "una": "Torre_Infernal",    # Nivel 5: Torre Infernal (foco continuo)
                                        "varias": "Torre_Bombardera" # Nivel 5: Torre Bombardera (ejemplo)
                                    }
                                },
                                "rafaga": {
                                    "pregunta": "¿Ataca aéreos o terrestres?",
                                    "opciones": {
                                        "aereos": "Tesla",           # Nivel 5: Tesla (ataque rápido, aéreo/terrestre)
                                        "terrestres": "Cañón"       # Nivel 5: Cañón (ejemplo)
                                    }
                                }
                            }
                        },
                        "genera": {
                            "pregunta": "¿Genera unidades de tierra o de aire?",
                            "opciones": {
                                "tierra": {
                                    "pregunta": "¿Genera una unidad individual o en oleadas?",
                                    "opciones": {
                                        "individual": "Choza_de_duendes", # Nivel 5: Choza de Duendes
                                        "oleadas": "Choza_de_bárbaros"    # Nivel 5: Choza de Bárbaros
                                    }
                                },
                                "aire": {
                                    "pregunta": "¿Genera una unidad fuerte o varias débiles?",
                                    "opciones": {
                                        "fuerte": "Jaula del Forzudo",   # Nivel 5: Jaula del forzudo (ejemplo)
                                        "varias": "Horno_de_espiritus"    # Nivel 5: Choza de Espíritus (ejemplo)
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

# Función para guardar el conocimiento en el archivo JSON
def guardar_conocimiento(data):
    with open(ARCHIVO_CONOCIMIENTO, "w", encoding="utf-8") as f:  # abro archivo en modo escritura
        json.dump(data, f, indent=4, ensure_ascii=False)           # vuelco el diccionario en formato JSON

# Clase principal que controla la interfaz y la lógica del juego
class JuegoAdivina:
    def __init__(self, ventana):                            # constructor recibe la ventana principal de Tk
        self.ventana = ventana                              # guardo referencia a la ventana
        self.conocimiento = cargar_conocimiento()          # cargo el árbol de conocimiento
        self.nodo_actual = self.conocimiento                # comienzo en la raíz del árbol
        self.historial = []                                # historial de nodos visitados para aprendizaje
        self.configurar_interfaz()                         # llamo a la función que crea la interfaz

    def configurar_interfaz(self):                         # construye los elementos visuales
        self.ventana.title("Adivina Quién - Clash Royale") # título de la ventana
        self.ventana.geometry("520x420")                   # tamaño inicial de la ventana

        self.label_titulo = tk.Label(self.ventana,        # etiqueta de título
                                     text="Adivina Quién: Clash Royale",
                                     font=("Arial", 14, "bold"))
        self.label_titulo.pack(pady=8)                    # la muestro con margen vertical

        self.label_pregunta = tk.Label(self.ventana,      # etiqueta donde se mostrará la pregunta
                                       text="Piensa en una carta...",
                                       font=("Arial", 12),
                                       wraplength=480)     # wraplength evita que la pregunta sea muy ancha
        self.label_pregunta.pack(pady=12)                 # la muestro con margen vertical

        # botones para las opciones (se configurarán dinámicamente)
        self.boton1 = tk.Button(self.ventana, text="Opción 1", width=40, command=None)
        self.boton2 = tk.Button(self.ventana, text="Opción 2", width=40, command=None)
        self.boton3 = tk.Button(self.ventana, text="Opción 3", width=40, command=None)
        self.boton1.pack(pady=4)                          # muestro los botones (se ocultarán/ajustarán según corresponda)
        self.boton2.pack(pady=4)
        self.boton3.pack(pady=4)

        # botón para iniciar o reiniciar el juego
        self.boton_inicio = tk.Button(self.ventana, text="Comenzar", command=self.iniciar)
        self.boton_inicio.pack(pady=12)

    def iniciar(self):                                    # comienza una nueva partida
        self.nodo_actual = self.conocimiento              # reseteo nodo actual a la raíz
        self.historial = []                               # limpio historial
        self.mostrar_pregunta(self.nodo_actual)           # muestro la primera pregunta

    def mostrar_pregunta(self, nodo):                     # muestra una pregunta o el resultado si es hoja
        if isinstance(nodo, dict):                        # si el nodo es un diccionario, es una pregunta
            pregunta = nodo["pregunta"]                   # obtengo el texto de la pregunta
            opciones = list(nodo["opciones"].keys())     # obtengo las claves de opciones (lista)

            self.label_pregunta.config(text=pregunta)    # actualizo la etiqueta con la pregunta
            self.boton_inicio.pack_forget()              # oculto el botón iniciar

            # configuro el primer botón con la primera opción
            # uso lambda para pasar la opción correspondiente al handler responder
            self.boton1.config(text=opciones[0].capitalize(),
                               command=lambda: self.responder(opciones[0]))
            self.boton1.pack(pady=4)                     # me aseguro que el botón esté visible

            # si hay una segunda opción, la muestro; si no, la oculto
            if len(opciones) > 1:
                self.boton2.config(text=opciones[1].capitalize(),
                                   command=lambda: self.responder(opciones[1]))
                self.boton2.pack(pady=4)
            else:
                self.boton2.pack_forget()

            # si hay una tercera opción, la muestro; si no, la oculto
            if len(opciones) > 2:
                self.boton3.config(text=opciones[2].capitalize(),
                                   command=lambda: self.responder(opciones[2]))
                self.boton3.pack(pady=4)
            else:
                self.boton3.pack_forget()

        else:
            # si el nodo NO es dict, se asume que es una cadena: nombre de la carta (hoja)
            self.mostrar_resultado(nodo)                   # muestro la confirmación de carta

    def responder(self, opcion):                          # maneja la respuesta del usuario a una pregunta
        self.historial.append((self.nodo_actual, opcion)) # guardo el nodo actual y la opción elegida
        siguiente = self.nodo_actual["opciones"][opcion] # obtengo el siguiente nodo asociado a la opción
        self.nodo_actual = siguiente                     # actualizo el nodo actual
        self.mostrar_pregunta(siguiente)                 # avanzo mostrando la siguiente pregunta o resultado

    def mostrar_resultado(self, carta):                   # muestra la carta propuesta y botones Sí/No
        self.label_pregunta.config(text=f"¿Tu carta es: {carta.replace('_', ' ')}?")  # muestro propuesta
        # botón Sí: si el usuario confirma, se considera acierto
        self.boton1.config(text="Sí", command=lambda: self.acertar(carta))
        # botón No: si el usuario niega, se entra al proceso de aprendizaje
        self.boton2.config(text="No", command=lambda: self.fallar(carta))
        # oculto el tercer botón en esta etapa
        self.boton3.pack_forget()
        # muestro solo los dos botones relevantes
        self.boton1.pack(pady=4)
        self.boton2.pack(pady=4)

    def acertar(self, carta):                              # maneja cuando el sistema acierta
        messagebox.showinfo("Acierto", f"Sabía que era {carta.replace('_', ' ')}.")  # notifico acierto
        self.reiniciar()                                  # reinicio la interfaz para nueva partida

    def fallar(self, carta):                               # proceso de aprendizaje cuando falla
        # pido al usuario el nombre correcto de la carta
        nueva_carta = simpledialog.askstring("Aprendizaje", "¿Cuál era tu carta (nombre corto sin espacios)?")
        if not nueva_carta:                               # si no se ingresó nada, cancelo aprendizaje
            messagebox.showwarning("Aprendizaje", "No se ingresó nombre de carta. Reiniciando.")
            self.reiniciar()
            return

        # pido una pregunta que distinga la nueva carta de la propuesta actual
        nueva_pregunta = simpledialog.askstring("Aprendizaje", f"Escribe una pregunta que distinga a '{nueva_carta}' de '{carta}':")
        if not nueva_pregunta:                            # si no se ingresó pregunta, cancelo aprendizaje
            messagebox.showwarning("Aprendizaje", "No se ingresó la nueva pregunta. Reiniciando.")
            self.reiniciar()
            return

        # pido cuál sería la respuesta correcta para la nueva carta
        respuesta_correcta = simpledialog.askstring("Aprendizaje", f"Para '{nueva_carta}', ¿cuál sería la respuesta a tu nueva pregunta? (escríbela exactamente):")
        if not respuesta_correcta:                        # si no se ingresó respuesta, cancelo aprendizaje
            messagebox.showwarning("Aprendizaje", "No se ingresó la respuesta correcta. Reiniciando.")
            self.reiniciar()
            return

        # obtengo el nodo padre y la opción desde el historial (último estado antes de llegar a la hoja)
        try:
            nodo_padre, opcion = self.historial[-1]
        except IndexError:
            # caso borde: si no hay historial, se reemplaza la raíz
            nodo_padre = self.conocimiento
            opcion = None

        # si no hay opción (se reemplaza raíz), creo un nuevo nodo raíz que distinga las cartas
        if opcion is None:
            nuevo_nodo = {
                "pregunta": nueva_pregunta,
                "opciones": {
                    respuesta_correcta.lower(): nueva_carta,
                    "otro": carta
                }
            }
            self.conocimiento = nuevo_nodo                     # sobrescribo la raíz con el nuevo subárbol
        else:
            # si sí había un nodo padre, reemplazo la opción en ese padre por un nuevo subárbol
            nodo_padre["opciones"][opcion] = {
                "pregunta": nueva_pregunta,
                "opciones": {
                    respuesta_correcta.lower(): nueva_carta,
                    "otro": carta
                }
            }

        guardar_conocimiento(self.conocimiento)                # guardo el árbol actualizado en JSON
        messagebox.showinfo("Aprendido", f"Ahora conozco a {nueva_carta}.")  # confirmo aprendizaje
        self.reiniciar()                                       # reinicio para nueva partida

    def reiniciar(self):                                       # restablece la interfaz al estado inicial
        self.boton_inicio.pack(pady=12)                        # muestro el botón comenzar
        self.label_pregunta.config(text="Piensa en otra carta...")  # mensaje inicial
        self.boton1.pack_forget()                              # oculto botones de opciones
        self.boton2.pack_forget()
        self.boton3.pack_forget()

# Punto de entrada: crea la ventana y ejecuta la aplicación
if __name__ == "__main__":
    root = tk.Tk()                                            # creo la ventana principal
    app = JuegoAdivina(root)                                  # instancia del juego, pasando la ventana
    root.mainloop()                                           # inicio el bucle principal de eventos de Tkinter
