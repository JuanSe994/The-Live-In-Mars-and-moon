import math 

# :copyright: 2026, The Live in Mars and Moon (TLIMM) app (APACHE LICENSE 2.0)
#  1. Constantes de datos de la app de bases analogas de marte y la luna

# Valores fisicos 

# Gravedades de la luna, marte y tierra
valor_gravedad_luna = 1.62 # m/s^2
valor_gravedad_marte = 3.71 
valor_gravedad_tierra = 9.81

# Temperaturas de la luna, marte y la tierra
temperatura_luna = -173 # °C
temperatura_marte = -63 
temperatura_tierra = 15 

# Presiones atmosféricas de la luna, marte y la tierra
presion_atmosferica_luna = 0.006 # atm
presion_atmosferica_marte = 0.006
presion_atmosferica_tierra = 1

# Densidades atmosféricas de la luna, marte y la tierra 
densidad_atmosferica_luna = 0
densidad_atmosferica_marte = 0.02
densidad_atmosferica_tierra = 1.2

# Composiciones atmosféricas de la luna, marte y la tierra
composicion_atmosferica_luna = "No hay una atmosfera significativa en la luna"
composicion_atmosferica_marte = "Principalmente Dioxido de carbono (CO2), con nitrogeno y Argon"
composicion_atmosferica_tierra = "Principalmente por oxigeno, nitrogeno y argon"

# Radiaciones de la luna, marte y la tierra
radiacion_luna = 1361 # W/m^2
radiacion_marte = 590
radiacion_tierra = 1361

#velocidad del viento (solo aplica en marte)
velocidad_viento_marte = 24 # m/s

# 2. Variables del terreno de la luna y marte 

# Densidades suelo 
densidad_suelo_luna = 1.5 # g/cm^3
densidad_suelo_marte = 1.9
densidad_suelo_tierra = 1.6

# Temperatura del suelo en marte y la luna
temp_suelo_luna = -20 # °C
temp_suelo_marte = -60
temp_suelo_tierra = 15

#  Pendientes
pendientePromedio_luna = 5 # grados
pendientePromedio_marte = 10 
pendientePromedio_tierra = 2 

# Porcentaje rugosidad del terreno
rugosidad_terreno_luna = 0.3 # 30%
rugosidad_terreno_marte = 0.5 
rugosidad_terreno_tierra = 0.2

#Tipo de suelo (regolito)
tipo_suelo_luna = "Regolito lunar"
tipo_suelo_marte = "Regolito marciano"
tipo_suelo_tierra = "Suelo terrestre"

# 3. Variables VITALES para bases en marte y la luna 

# PI (presion Interna) para bases en marte y la luna
pi_luna = 101.3 # kPa
pi_marte = 101.3

# Nivel de O2 para bases en marte y la luna
nivel_o2_luna = 21 # %
nivel_o2_marte = 21

# Nivel de CO2 para bases en marte y la luna 
nivel_co2_luna = 0.04 # % 
nivel_co2_marte = 0.04

# Humedad Relativa para bases en marte y la luna
humedad_relativa_luna = 50 # %
humedad_relativa_marte = 50

# Temperatura interna bases en marte y la luna 
tempinterna_luna = 20 # grados celcius
tempinterna_marte = 20

# Duración de la misión en marte y la luna
DURACION_MISION_LUNA = 14 # días
DURACION_MISION_MARTE = 30 # soles

# Consumo de energia en bases en marte y la luna
consumo_energia_luna = 300 # kWh
consumo_energia_marte = 29500 # basado a 30 soles

# Produccion  de energia promedio en bases en marte y la luna (basado en panales solares y energia de baterias Li-Ion)
produccion_energia_luna = 600 #Kwh
produccion_energia_marte = 29520 #fision nuclear


# Librerias :sadface:  
DATOS_LUNA = {
    "nombre": "Luna",
    "gravedad": valor_gravedad_luna,
    "temperatura": temperatura_luna,
    "presion_atmosferica": presion_atmosferica_luna,
    "densidad_atmosferica": densidad_atmosferica_luna,
    "composicion_atmosferica": composicion_atmosferica_luna,
    "radiacion": radiacion_luna,
    "densidad_suelo": densidad_suelo_luna,
    "temp_suelo": temp_suelo_luna,
    "pendiente_Promedio": pendientePromedio_luna, 
    "rugosidad_terreno": rugosidad_terreno_luna,
    "tipo_suelo": tipo_suelo_luna,
    "presion_interna": pi_luna, 
    "nivel_O2": nivel_o2_luna,
    "nivel_CO2": nivel_co2_luna,
    "humedad_relativa": humedad_relativa_luna,
    "temp_interna": tempinterna_luna,
    "duracion_mision": DURACION_MISION_LUNA,
    "consumo_energia": consumo_energia_luna,
    "produccion_energia": produccion_energia_luna,
}

DATOS_MARTE = {
    "nombre": "Marte",
    "gravedad": valor_gravedad_marte,
    "temperatura": temperatura_marte,
    "presion_atmosferica": presion_atmosferica_marte,
    "densidad_atmosferica": densidad_atmosferica_marte,
    "composicion_atmosferica": composicion_atmosferica_marte,
    "radiacion": radiacion_marte,
    "velocidad_viento": velocidad_viento_marte,
    "densidad_suelo": densidad_suelo_marte,
    "temp_suelo": temp_suelo_marte,
    "pendiente_Promedio": pendientePromedio_marte,
    "rugosidad_terreno": rugosidad_terreno_marte,
    "tipo_suelo": tipo_suelo_marte,
    "presion_interna": pi_marte,
    "nivel_O2": nivel_o2_marte,
    "nivel_CO2": nivel_co2_marte,
    "humedad_relativa": humedad_relativa_marte,
    "temp_interna": tempinterna_marte,
    "duracion_mision": DURACION_MISION_MARTE,
    "consumo_energia": consumo_energia_marte,
    "produccion_energia": produccion_energia_marte,
}

DATOS_TIERRA = {
    "nombre": "Tierra",
    "gravedad": valor_gravedad_tierra,
    "temperatura": temperatura_tierra,
    "presion_atmosferica": presion_atmosferica_tierra,
    "densidad_atmosferica": densidad_atmosferica_tierra,
    "composicion_atmosferica": composicion_atmosferica_tierra,
    "radiacion": radiacion_tierra,
    "densidad_suelo": densidad_suelo_tierra,
    "temp_suelo": temp_suelo_tierra,
    "pendiente_Promedio": pendientePromedio_tierra,
    "rugosidad_terreno": rugosidad_terreno_tierra,
    "tipo_suelo": tipo_suelo_tierra,
}






