from lambda_function import session, download_image, prepare_image

print("Inputs:", [(i.name, i.shape) for i in session.get_inputs()])
print("Outputs:", [(o.name, o.shape) for o in session.get_outputs()])

URL = "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"
image = download_image(URL)
tensor = prepare_image(image)
print("Tensor shape:", tensor.shape)

print("Q3:", round(float(tensor[0, 0, 0, 0]), 3))

output = session.run(["output"], {"input": tensor})[0]
print("Q4:", round(float(output.reshape(-1)[0]), 3))