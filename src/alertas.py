
def avaliar(dados):
    alertas = []

    if dados["temperatura_transponder"] > 80:
        alertas.append("Temperatura crítica no transponder")

    if dados["latencia_ms"] > 200:
        alertas.append("Latência elevada detectada")

    if dados["saude_antena"] < 60:
        alertas.append("Saúde da antena comprometida")

    if dados["beam_steering"] == "DESALINHADO":
        alertas.append("Falha no beam steering")

    return alertas
