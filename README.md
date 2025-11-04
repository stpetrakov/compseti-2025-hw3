# Chat over TCP/UDP

## Описание
Простое приложение для обмена сообщениями по протоколам **TCP** и **UDP**.  
Реализованы клиент и сервер, позволяющие обмениваться сообщениями в локальной сети или через интернет при наличии проброшенного порта.  

---

## Функциональность
- Поддержка протоколов **TCP** и **UDP**  
- Четыре режима работы:
  1. `tcp server` — сервер TCP-чата  
  2. `tcp client` — клиент TCP-чата  
  3. `udp server` — сервер UDP-чата  
  4. `udp client` — клиент UDP-чата  
- TCP-сервер обрабатывает несколько клиентов с помощью `selectors`  
- UDP-сервер ретранслирует сообщения всем известным клиентам  
- Единый CLI-интерфейс для всех режимов  

---

## Структура проекта
```
netchat_clean/
├── chat.py                     # основной CLI для запуска
├── src/
│   └── netchat/
│       ├── __init__.py
│       ├── common.py           # общие функции
│       ├── tcp_server.py       # TCP-сервер
│       ├── tcp_client.py       # TCP-клиент
│       ├── udp_server.py       # UDP-сервер
│       └── udp_client.py       # UDP-клиент
└── README.md
```

---

## Установка и запуск

### 1. Создание окружения
```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install --upgrade pip
```

### 2. TCP-чат
Сервер:
```bash
python3 chat.py tcp server --port 5000
```
Клиент:
```bash
python3 chat.py tcp client 127.0.0.1 5000
```

### 3. UDP-чат
Сервер:
```bash
python3 chat.py udp server --port 5001
```
Клиент:
```bash
python3 chat.py udp client 127.0.0.1 5001
```

---

## Пример работы

### TCP
```
Server> python3 chat.py tcp server --port 5000
TCP server listening on 0.0.0.0:5000

Client> python3 chat.py tcp client 127.0.0.1 5000
Connected to 127.0.0.1:5000. Type messages and press Enter.
```

### UDP
```
Server> python3 chat.py udp server --port 5001
UDP server listening on 0.0.0.0:5001

Client> python3 chat.py udp client 127.0.0.1 5001
Connected (UDP) to 127.0.0.1:5001. Type messages, Enter to send.
```

---

## Захват и анализ трафика

### Захват (Linux / macOS)
```bash
sudo tcpdump -i any tcp port 5000 -w /tmp/chat_tcp_5000.pcap
sudo tcpdump -i any udp port 5001 -w /tmp/chat_udp_5001.pcap
```

### Анализ (tshark)
```bash
tshark -r /tmp/chat_tcp_5000.pcap -q -z conv,tcp
tshark -r /tmp/chat_udp_5001.pcap -q -z conv,udp
tshark -r /tmp/chat_tcp_5000.pcap -q -z io,stat,0
```

## Объяснение происходящего (пример для отчёта)
### Пример для TCP

При запуске tcpdump с фильтром tcp port 5000 были захвачены только пакеты, относящиеся к обмену между клиентом и сервером чата.

В начале виден TCP Handshake (SYN → SYN/ACK → ACK), подтверждающий установление соединения.
Далее — сегменты с данными (строки сообщений) и ответы с ACK от получателя.
После завершения сессии фиксируется TCP FIN/ACK, обозначающий корректное закрытие соединения.

Посторонний трафик (ARP, DNS, mDNS, ICMP) отсутствует благодаря фильтрации по интерфейсу lo0 и порту 5000.

### Пример для UDP

В захвате по фильтру udp port 5001 видно только обмен датаграммами между клиентом и сервером.
Так как UDP не устанавливает соединение, отсутствует фаза Handshake.
Каждое сообщение чата отправляется отдельным пакетом, сервер ретранслирует его остальным участникам.

За счёт фильтрации по интерфейсу lo0 и порту 5001 исключён посторонний трафик — в .pcap содержатся только полезные UDP-дейтаграммы приложения.
