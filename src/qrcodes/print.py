import qrcode

for i in range(11, 12):
  print(f'{i}')
  img = qrcode.make(f'{i}')
  img.save(f'{i}.png')