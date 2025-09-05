
from contextlib import contextmanager
import zipfile
import io

class algodoo_maker:
	def __init__(self, filename):
		self.filename = filename
		self.algodoo_file = open(self.filename+'.phn', 'w')
		self.zipfile = zipfile.ZipFile(filename+'.phz', 'w')

	def make_obj(self, name, val):
		self.algodoo_file.write('%s := %s;\n' % (name, str(val)))

	@contextmanager
	def make_group(self, name):
		try:
			self.algodoo_file.write('%s {\n' % (name))
			yield self
		finally:
			self.algodoo_file.write('};\n\n')

	def out_zip(self):
		self.algodoo_file.flush()
		self.zipfile.write(self.filename+'.phn', arcname='scene.phn')
