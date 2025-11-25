import sys, math
from PIL import Image

def main():
  try:
    filename = sys.argv[1]
    resolution = int(sys.argv[2])
  except:
    print('usage: python main.py [filename] [resolution]')
    exit(1)
  try:
    with Image.open(filename).convert('RGB') as img:
      img.load()
  except:
    print('file not found')
    exit(1)

  asciiString = '''@$B%8&WM#*064YXQZ532mwkbdpqhaOLCJ7U1Ixzocvunrjftl/|({[?-+~<i!;:^",'`. '''
  asciiString = asciiString[::-1]
  width, height = img.size
  scale = width/resolution
  xScale = 2 # raw plaintext characters are 2:1 ratio
  yResolution = height/scale
  asciiImage = [[0 for x in range(math.floor(yResolution))] for y in range((resolution*xScale))]


  for asciiX in range(resolution*xScale):
    left = asciiX * scale / xScale
    right = round(((asciiX + 1) * scale / xScale), 5) # round() for floating point errors

    for asciiY in range(math.floor(yResolution)):
      top = asciiY * scale
      bottom = round(((asciiY + 1) * scale), 5) # and again
      asciiSum = 0.0
      asciiSumInstances = 0

      for xPixel in range(int(math.floor(left)), int(math.ceil(right))):

        for yPixel in range(int(math.floor(top)), int(math.ceil(bottom))):

          overlapX = min(xPixel + 1, right) - max(xPixel, left)
          overlapY = min(yPixel + 1, bottom) - max(yPixel, top)

          overlap = (overlapX + overlapY) / 2
          r, g, b = img.getpixel((xPixel, yPixel))
          pixelBrightness = round((r + g + b) / 3)
          asciiSum += pixelBrightness * overlap
          asciiSumInstances+=1*overlap

      asciiSum = (asciiSum / asciiSumInstances)

      asciiImage[asciiX][asciiY] = round(asciiSum)



  for i in range(len(asciiImage[0])):
    line = ''
    for j in range(len(asciiImage)):
      brightness = asciiImage[j][i] / 255
      line += asciiString[round(brightness * (len(asciiString) - 1))]
    print(line)


if __name__ == '__main__':
  main()

