#define Y A7
#define X A6
#define SW 2

void setup() {
  Serial.begin(115200);
  pinMode(X, INPUT);
  pinMode(Y, INPUT);
  pinMode(SW, INPUT_PULLUP);
}

void loop() {
  int x;
  int y;
  int sw;

  x = analogRead(X);
  y = analogRead(Y);
  sw = digitalRead(SW);

  Serial.print(x);
  Serial.print(',');
  Serial.print(y);
  Serial.print(',');
  Serial.println(sw);


  delay(5);
}
