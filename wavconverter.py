import wave

# encode

def encode(rawfilepath):
		
	with open(rawfilepath, "rb") as rawf:
		with wave.open("encoded.wav", "wb") as encoded:
			rawdata = rawf.read()
			encoded.setframerate(384000)
			encoded.setnchannels(1)
			encoded.setsampwidth(1)
			encoded.setnframes(len(rawdata))
			encoded.writeframes(rawdata)


#decode

def decode(encodedfilepath, decodedfilename):
	with wave.open(encodedfilepath, "rb") as encoded:
		with open(decodedfilename, "wb") as decoded:
			decoded.write(encoded.readframes(1024**4))

if __name__ == "__main__":
	match eord := input("エンコードの場合はe、デコードはd>>>"):
		
		case "e":
			encode(input("エンコードしたいファイルのパス>>>"))
			
		case "d":
			decode(input("デコードしたいファイルのパス>>>"), input("デコードされたファイルの名前>>>"))

