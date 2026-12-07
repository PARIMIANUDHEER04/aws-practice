import socket
import ssl

BROKER_HOST = "b-5b0cc76b-f8c5-48da-8f94-0b952bfcc6e2-1.mq.ap-south-1.amazonaws.com"
BROKER_PORT = 61614
QUEUE_NAME = "/queue/my-python-test-queue"
USERNAME = "username"
PASSWORD = "password@123"

print("1. Connecting consumer via raw SSL socket...")
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(10.0)

context = ssl.create_default_context()
wrapped_sock = context.wrap_socket(sock, server_hostname=BROKER_HOST)
wrapped_sock.connect((BROKER_HOST, BROKER_PORT))
print("2. SSL Connection established!")

# STOMP Frames
connect_frame = (
    f"CONNECT\n"
    f"accept-version:1.1\n"
    f"host:{BROKER_HOST}\n"
    f"login:{USERNAME}\n"
    f"passcode:{PASSWORD}\n"
    f"\n"
    f"\x00"
)

subscribe_frame = (
    f"SUBSCRIBE\n"
    f"id:sub-1\n"
    f"destination:{QUEUE_NAME}\n"
    f"ack:auto\n"
    f"\n"
    f"\x00"
)

disconnect_frame = f"DISCONNECT\n\n\x00"

try:
  # Authenticate
  print("3. Authenticating with broker...")
  wrapped_sock.sendall(connect_frame.encode("utf-8"))
  response = wrapped_sock.recv(4096)
  print(f"Broker Response: {response.decode('utf-8', errors='ignore')}")

  # Subscribe to queue
  print(f"4. Subscribing to {QUEUE_NAME}...")
  wrapped_sock.sendall(subscribe_frame.encode("utf-8"))

  # Listen for incoming message (using wrapped_sock timeout)
  print("5. Listening for incoming messages...")
  wrapped_sock.settimeout(5.0)
  
  try:
    msg_response = wrapped_sock.recv(4096)
    print("\n📥 RECEIVED MESSAGE:")
    print("-" * 40)
    print(msg_response.decode("utf-8", errors="ignore"))
    print("-" * 40)
  except socket.timeout:
    print("⏰ Timeout: No messages found in queue.")

  # Disconnect cleanly
  wrapped_sock.sendall(disconnect_frame.encode("utf-8"))
  wrapped_sock.close()
  print("6. Consumer disconnected cleanly.")

except Exception as e:
  print(f"❌ An error occurred: {e}")
  try:
    wrapped_sock.close()
  except:
    pass