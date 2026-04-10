import paho.mqtt.client as mqtt

# -------- CONFIG --------
BROKER = "broker.hivemq.com"
PORT = 1883
TOPICO = "cp1/silo/status"

# -------- AO CONECTAR --------
def on_connect(client, userdata, flags, rc):
    print("Conectado ao broker MQTT!")
    client.subscribe(TOPICO)

# -------- AO RECEBER --------
def on_message(client, userdata, msg):
    mensagem = msg.payload.decode()

    print("\nMensagem recebida:", mensagem)

    if mensagem == "Silo abastecido":
        print(">>> Silo abastecido")

    elif mensagem == "Silo em consumo":
        print(">>> Silo em consumo")

    elif mensagem == "Silo vazio":
        print(">>> Silo vazio")

# -------- CLIENTE --------
client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

# -------- CONEXÃO --------
client.connect(BROKER, PORT, 60)

print("Aguardando mensagens...")

client.loop_forever()