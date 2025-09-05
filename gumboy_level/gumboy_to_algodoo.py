import numpy as np
import math
from objects import gumboy_msf
from objects import algodoo_maker
import os

from objects import binrw
byr_map = binrw.binread()

FILENAME = 'Data/Levels/BONUS 1.MAP'
STARTPOS = 0x478


byr_map.load_file(FILENAME)
all_objects = []
byr_map.seek(STARTPOS)
for _ in range(byr_map.int_u32()):
	msf_obj = gumboy_msf.msf_object(byr_map)
	#msf_obj.floats_1[0] *= -1
	#msf_obj.floats_2[0] *= -1
	#msf_obj.floats_3[0] *= -1
	#msf_obj.floats_4[0] *= -1
	#print(msf_obj)
	all_objects.append(msf_obj)


all_x = [x.floats_1[1] for x in all_objects]
all_y = [x.floats_1[0] for x in all_objects]
min_x = min(all_x)
min_y = min(all_y)
max_x = max(all_x)
max_y = max(all_y)


def get_path(basepath, meshpath):
	meshpath = meshpath.upper()
	meshpath = basepath+meshpath.replace('GMS', 'CACHE')
	return meshpath

startpath = 'G:\\Projects\\binreverse_engeneer\\'

algodoo_make_obj = algodoo_maker.algodoo_maker('out')

zoomd = 25

def meshgetter(filename):
	mesh_map = binrw.binread()
	if mesh_map.load_file(filename):
		mesh_something = mesh_map.int_u32()
		mesh_something1 = mesh_map.int_u32()
		mesh_something2 = mesh_map.int_u32()
		mesh_something3 = mesh_map.arr_float(mesh_something2*2)
		frombuf = np.array(mesh_something3).reshape((-1, 2))
		xd = frombuf[:,0]
		yd = frombuf[:,1]
		frombuf[:] /= zoomd
		return frombuf

texdone = []
def add_texture(tex_name):
	texname = get_path(startpath+'Data\\Textures\\', tex_name)
	if texname not in texdone: 
		algo_obj.zipfile.write(texname, arcname=os.path.basename(texname))
		texdone.append(texname)
	return os.path.basename(texname)

maxmesh = 0
meshc = 0
debugshapesize = 3

def between_from_one(minputv, maxval, value): return (minputv*(1-value))+(maxval*value)

def between_to_one(minputv, maxval, value): return 0 if minputv == maxval else (value-minputv)/(maxval-minputv)

for msf_obj in all_objects:
	posx = (msf_obj.floats_1[1])/zoomd
	posy = (msf_obj.floats_1[0])/zoomd

	endx = (msf_obj.floats_3[1])/zoomd
	endy = (msf_obj.floats_3[0])/zoomd

	#rot = msf_obj.floats_1[5]
	#rot = rot/180
	if not msf_obj.flag_item:
		meshpath = msf_obj.gfxname.decode().replace('\\', '/').upper()
		meshpath = 'Data/Objects/'+meshpath.replace('GMS', 'CACHE')
		meshbuf = meshgetter(meshpath)
		if meshbuf is not None:
			if maxmesh>meshc or maxmesh==0:
				x_v = between_to_one(min(meshbuf[:,0]), max(meshbuf[:,0]), meshbuf[:,0])
				y_v = between_to_one(min(meshbuf[:,1]), max(meshbuf[:,1]), meshbuf[:,1])

				meshbuf[:,0] = between_from_one(posx, endx, x_v)
				meshbuf[:,1] = between_from_one(posy, endy, y_v)

				posx = between_from_one(posx, endx, 0.5)
				posy = between_from_one(posy, endy, 0.5)

				#if meshpath == 'Data/Objects/MESHDEF/0021.CACHE':
					#with algodoo_make_obj.make_group('Scene.AddCircle') as algo_obj:
					#	algo_obj.make_obj('pos', '[%s, %s]' % (msf_obj.floats_1[1]/zoomd, msf_obj.floats_1[0]/zoomd))
					#	algo_obj.make_obj('radius', debugshapesize)
					#	algo_obj.make_obj('color', '[1, 0, 0, 1]')
					#with algodoo_make_obj.make_group('Scene.AddCircle') as algo_obj:
					#	algo_obj.make_obj('pos', '[%s, %s]' % (msf_obj.floats_2[1]/zoomd, msf_obj.floats_2[0]/zoomd))
					#	algo_obj.make_obj('radius', debugshapesize)
					#	algo_obj.make_obj('color', '[0, 1, 0, 1]')
					#with algodoo_make_obj.make_group('Scene.AddCircle') as algo_obj:
					#	algo_obj.make_obj('pos', '[%s, %s]' % (msf_obj.floats_3[1]/zoomd, msf_obj.floats_3[0]/zoomd))
					#	algo_obj.make_obj('radius', debugshapesize)
					#	algo_obj.make_obj('color', '[0, 0, 1, 1]')
					#with algodoo_make_obj.make_group('Scene.AddCircle') as algo_obj:
					#	algo_obj.make_obj('pos', '[%s, %s]' % (msf_obj.floats_4[1]/zoomd, msf_obj.floats_4[0]/zoomd))
					#	algo_obj.make_obj('radius', debugshapesize)
					#	algo_obj.make_obj('color', '[1, 0, 1, 1]')

				#print('')
				#print(meshpath, [msf_obj.floats_1])
	
				#for propnum, propdata in msf_obj.partprops:
				#	if propnum == 4:
				#		print(propdata.unknowns)

				with algodoo_make_obj.make_group('Scene.addPolygon') as algo_obj:
					algo_obj.make_obj('pos', '[%s, %s]' % (posx, posy))
					algo_obj.make_obj('surfaces', [meshbuf.tolist()])
					algo_obj.make_obj('glued', 'true')
					algo_obj.make_obj('angle', 0)
		
					for propnum, propdata in msf_obj.partprops:
						algo_obj.make_obj('glued', 'true')
						if propnum == 9:
							b,g,r,a = propdata.color.color_data.tolist()
							algo_obj.make_obj('color', '[%s, %s, %s, %s]' % (r/255,g/255,b/255,a/255))
						if propnum == 4:
							algo_obj.make_obj('texture', '"%s"' % add_texture(propdata.tex_name))
							#algo_obj.make_obj('color', '[%s, %s, %s, %s]' % (r/255,g/255,b/255,a/255))
							#print(propdata.unknowns, propdata.tex_name)
			meshc += 1

	else:
		with algodoo_make_obj.make_group('Scene.addBox') as algo_obj:
			algo_obj.make_obj('pos', '[%s, %s]' % (posx, posy))
			algo_obj.make_obj('size', [2.5, 2.5])
			algo_obj.make_obj('glued', 'true')
			for propnum, propdata in msf_obj.partprops:
				algo_obj.make_obj('glued', 'true')
				algo_obj.make_obj('texture', '"%s"' % add_texture(msf_obj.gfxname.decode()))
				algo_obj.make_obj('textureMatrix', [2,0,2,0,2,2,0,0,4])

				if propnum == 9:
					r,g,b,a = propdata.color.color_data.tolist()
					algo_obj.make_obj('color', '[%s, %s, %s, %s]' % (r/255,g/255,b/255,a/255))


algo_obj.out_zip()