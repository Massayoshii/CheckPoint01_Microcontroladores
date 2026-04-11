# 🛰️ Monitoramento Inteligente de Silo com ESP32 (IoT)

Projeto desenvolvido para a disciplina de Microcontroladores, com o objetivo de simular o monitoramento de nível de um silo utilizando ESP32, sensor ultrassônico, servo motor, LEDs e comunicação MQTT.

---

## 🎯 Objetivo

Criar um sistema automatizado capaz de:

- Medir o nível de um silo
- Controlar a abertura/fechamento de uma comporta
- Indicar o estado com LEDs
- Enviar dados em tempo real via MQTT

---

## ⚙️ Tecnologias utilizadas

- ESP32
- Sensor Ultrassônico HC-SR04
- Servo Motor
- MQTT (broker HiveMQ)
- Python (monitoramento)
- Wokwi (simulação)

---

## 🔌 Funcionamento do sistema

O sistema opera com base na distância medida pelo sensor:

| Distância | Estado do Silo | Ação |
|----------|--------------|------|
| < 10 cm  | Silo cheio | Comporta fechada + LED verde |
| 10–30 cm | Em consumo | Monitoramento |
| > 30 cm  | Silo vazio | Comporta aberta + LED vermelho |

---

## 💡 Indicação com LEDs

- 🟢 LED Verde → Silo cheio (comporta fechada)
- 🔴 LED Vermelho → Silo vazio ou em abastecimento

---

## 📡 Comunicação MQTT

O ESP32 envia mensagens apenas quando há mudança de estado:

- `Silo abastecido`
- `Silo em consumo`
- `Silo vazio`

---

## 🐍 Monitoramento em Python

Um script em Python foi utilizado para receber e exibir os dados MQTT em tempo real.

---

## 🔗 Simulação no Wokwi

Acesse o projeto completo:
👉 https://wokwi.com/projects/460915110829587457

---

## 🧠 Conceitos aplicados

- Internet das Coisas (IoT)
- Automação
- Sensores e atuadores
- Comunicação MQTT
- Programação embarcada

---

## 🚀 Autor

Projeto desenvolvido por Massayoshi Bando Fogaca e Silva
