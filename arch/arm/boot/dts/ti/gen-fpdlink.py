#!/usr/bin/python3

import re

with open('dra76-evm-fpdlink-d3-ub953-imx390.dtso.in', 'r') as f:
	template = f.read()

for port in range(4):
	data = template
	data = re.sub(r'\${nport}', str(port), data)
	data = re.sub(r'\${i2c-alias}', str(port + 0x44), data)

	fname = 'dra76-evm-fpdlink-d3-ub953-imx390-{}.dtso'.format(port)

	with open(fname, 'w') as f:
		f.write(data)



with open('dra76-evm-fpdlink-sd-ub913-ov10635.dtso.in', 'r') as f:
	template = f.read()

for port in range(4):
	data = template
	data = re.sub(r'\${nport}', str(port), data)
	data = re.sub(r'\${i2c-alias}', str(port + 0x44), data)

	fname = 'dra76-evm-fpdlink-sd-ub913-ov10635-{}.dtso'.format(port)

	with open(fname, 'w') as f:
		f.write(data)



with open('dra76-evm-fpdlink-li-ub971-imx390.dtso.in', 'r') as f:
	template = f.read()

for port in range(4):
	data = template
	data = re.sub(r'\${nport}', str(port), data)
	data = re.sub(r'\${i2c-alias}', str(port + 0x44), data)

	fname = 'dra76-evm-fpdlink-li-ub971-imx390-{}.dtso'.format(port)

	with open(fname, 'w') as f:
		f.write(data)
