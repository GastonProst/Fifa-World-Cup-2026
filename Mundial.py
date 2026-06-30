import pandas as pd
df = pd.read_excel('mundialplantilla.xlsx')


df[['CLUB', 'PAIS_CLUB']] = df['CLUB'].str.split("(", expand=True)#voy a separar la columna de club en club y pais del club para poder analizar mejor los datos
df['PAIS_CLUB'] = '('+df['PAIS_CLUB']#agregue el parentesis de apertura que se perdio al separar la columna
df[['Pais_Que_Representan','CODIGO_PAIS']] = df['Pais_Que_Representan'].str.split("(", expand=True)#voy a separar la columna de pais que representan en pais y codigo de pais para poder analizar mejor los datos
df['CODIGO_PAIS'] = '(' + df['CODIGO_PAIS']#agregue el parentesis de apertura que se perdio al separar la columna
df=df.rename(columns={'Pais_Que_Representan': 'PAIS_DE_ORIGEN'})#cambie el nombre de la columna 
df=df[['NOMBRE(S)', 'APELLIDO(S)', 'CLUB', 'PAIS_CLUB', 'PAIS_DE_ORIGEN', 'CODIGO_PAIS']]#movi la columna de pais que representan al final para que quede mas ordenado el dataframe



#--------------------------------------------------------------------------------------------------------
#que equipos aportan mas jugadores a la seleccion y cuantos equipos diferentes aportan jugadores a la seleccion
equipos_con_mas_jugadores = df.groupby('CLUB').size().reset_index(name='CANTIDAD_DE_JUGADORES').sort_values(by='CANTIDAD_DE_JUGADORES', ascending=False).head(10)
print(equipos_con_mas_jugadores)
cantidad_de_equipos = df['CLUB'].unique()
print(f"La cantidad de equipos diferentes es: {len(cantidad_de_equipos)}")
#--------------------------------------------------------------------------------------------------------
#los paises que tienen mas jugadores jugando en sus ligas y cuales menos
df['mismo_pais'] = df['CODIGO_PAIS'] == df['PAIS_CLUB']
DATOS = df.groupby('PAIS_DE_ORIGEN')['mismo_pais'].agg(
    JUEGAN_EN_SU_PAIS='sum',
    PORCENTAJE=lambda x : (x.sum() / 26 * 100).round(2)
)
print(DATOS.sort_values(by='JUEGAN_EN_SU_PAIS', ascending=False).head(10))
print(DATOS.sort_values(by='JUEGAN_EN_SU_PAIS', ascending=False).tail(10))
#--------------------------------------------------------------------------------------------------------
#cual equipo aporta mas jugadores a la seleccion de cada pais y cuantos jugadores aporta
CLUBES = df.groupby(['PAIS_DE_ORIGEN', 'CLUB']).size().reset_index(name='CANTIDAD_DE_JUGADORES')
CLUBES = CLUBES.sort_values(by='CANTIDAD_DE_JUGADORES', ascending=False)
TOPCLUBES = CLUBES.groupby('PAIS_DE_ORIGEN').head(1)
TOPCLUBES = TOPCLUBES.sort_values(by='PAIS_DE_ORIGEN', ascending=True)
print(TOPCLUBES)
#--------------------------------------------------------------------------------------------------------

