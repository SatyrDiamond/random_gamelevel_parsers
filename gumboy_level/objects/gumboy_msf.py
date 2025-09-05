
PRINT_DATA = 1

class msf_color:
	def __init__(self, byr_map):
		self.color_on = byr_map.int_u8()
		self.color_data = byr_map.arr_int_u8(4)
	def __repr__(self):
		return self.color_data.tobytes().hex() if self.color_on else 'NoColor'

def get_partprop(byr_map, vis):
	num = byr_map.int_u32()
	#if not vis: print('partprop #'+str(num))
	if num == 9: return 9, msf_partprop_9(byr_map, vis)
	elif num == 4: return 4, msf_partprop_4(byr_map, vis)
	elif num == 1: return 1, msf_partprop_1(byr_map, vis)
	elif num == 10: return 10, msf_partprop_10(byr_map, vis)
	elif num == 8: return 8, msf_partprop_8(byr_map, vis)
	else: 
		if num:
			print('unknown partpropnum', num)
			print(  byr_map.raw(44).hex()  )
			exit()

class msf_partprop_9:
	def __init__(self, byr_map, vis):
		self._unknowns = []
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.float()    )
		self.color = msf_color(byr_map)
		self.color2 = msf_color(byr_map)
		self._unknowns.append(    byr_map.int_u32()    )
		self._unknowns.append(    byr_map.int_u32()    )
		self._unknowns.append(    byr_map.int_u16()    )
		if vis: print('partprop_9', self._unknowns, self.color, self.color2)

class msf_partprop_10:
	def __init__(self, byr_map, vis):
		self._unknowns = []
		self._unknowns.append(    byr_map.int_u32()    )
		self._unknowns.append(    byr_map.raw(byr_map.int_u32()).hex()    )
		if vis: print('partprop_10', self._unknowns)

class msf_partprop_1:
	def __init__(self, byr_map, vis):
		self.cmddata1 = b''
		self.cmddata2 = b''
		self.cmddata3 = b''
		self.cmddata4 = b''

		size2 = byr_map.int_s32()
		if vis: print('partprop_1', size2)
		if size2:
			self.flag1 = byr_map.int_u8()
			self.flag2 = byr_map.int_u8()
			self.flag3 = byr_map.int_u8()
			self.flag4 = byr_map.int_u8()
			if self.flag1: self.cmddata1 = byr_map.raw(byr_map.int_u32()).hex()
			if self.flag2: self.cmddata2 = byr_map.raw(byr_map.int_u32()).hex()
			if self.flag3: self.cmddata3 = byr_map.raw(byr_map.int_u32()).hex()
			if self.flag4: self.cmddata4 = byr_map.raw(byr_map.int_u32()).hex()
			if vis: print('    ', len(self.cmddata1), len(self.cmddata2), len(self.cmddata3), len(self.cmddata4))

			#if vis: print()

class msf_partprop_4:
	def __init__(self, byr_map, vis):
		self.tex_rot = byr_map.float()
		self.tex_id = byr_map.int_u32()
		self.tex_name = byr_map.raw(byr_map.int_u32()).decode()
		self._unknowns = []
		self._unknowns.append(    byr_map.int_u8()    )
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.float()    )
		self._unknowns.append(    byr_map.int_u32()    )
		if vis: print('partprop_4', [self.tex_rot, self.tex_id, self.tex_name], self._unknowns)

class msf_partprop_8:
	def __init__(self, byr_map, vis):
		self._unknowns = []
		self._unknowns2 = []
		self._unknowns3 = []
		self._unknowns.append(    byr_map.int_u8()    )
		self._unknowns.append(    byr_map.int_s32()    )
		self._unknowns.append(    byr_map.int_s32()    )
		self._unknowns.append(    byr_map.int_s32()    )
		self._unknowns.append(    byr_map.int_s32()    )
		self._unknowns.append(    byr_map.int_s32()    )
		self._unknowns.append(    byr_map.int_s32()    )

		size_something = byr_map.int_s32()
		if vis: 
			print('partprop_8', size_something, self._unknowns)
		if size_something>0:
			sidewalk_size = byr_map.int_u32()
			if sidewalk_size:
				self._unknowns2 = []
				self._unknowns2.append(    byr_map.raw(sidewalk_size)    )
				self._unknowns2.append(    byr_map.float()    )
				self._unknowns2.append(    byr_map.float()    )
				self._unknowns2.append(    byr_map.float()    )
				self._unknowns2.append(    byr_map.int_s32()    )
				self._unknowns2.append(    byr_map.int_s32()    )
				if vis: print('    ',   self._unknowns2  )

class msf_object:
	def __init__(self, byr_map):
		self.floatv = byr_map.float()
		self.floats_1 = byr_map.arr_float(8)
		self.rawset_1 = byr_map.raw(46)
		self.floats_2 = byr_map.arr_float(8)
		self.rawset_2 = byr_map.raw(46)
		self.floats_3 = byr_map.arr_float(8)
		self.rawset_3 = byr_map.raw(46)
		self.floats_4 = byr_map.arr_float(8)
		self.rawset_4 = byr_map.raw(46)
		self.somethingid = byr_map.int_u32()
		self.name = byr_map.raw(byr_map.int_u32())
		self.flag1 = byr_map.int_u8()
		self.flag_item = byr_map.int_u8()
		self.flag3 = byr_map.int_u8()
		self.flag4 = byr_map.int_u8()
		self.flag5 = byr_map.int_u8()

		self.flag2val = None
		if self.flag_item: self.flag2val = byr_map.int_s32()
		self.gfxname = byr_map.raw(byr_map.int_u32())

		if PRINT_DATA: print('-------------------------------------', 'OBJECT' if self.flag_item else 'MESH')

		self._unk1 = byr_map.arr_int_s32(2)

		if PRINT_DATA: 
			print(self.flag1, self.flag_item, self.flag3, self.flag4, self.flag5, self._unk1)

		self.partprops = []
		while True:
			outm = get_partprop(byr_map, PRINT_DATA)
			if not outm: break
			self.partprops.append(outm)

		self.enddata = byr_map.raw(44).hex()

	def __repr__(self):
		if self.flag_item: return '[msf item: %s %s]' % (self.name, self.gfxname)
		else:  return '[msf solid: %s %s]' % (self.name, self.gfxname)



class msf_header:
	def __init__(self, byr_map, filename):
		self._unknowns = []
		self._unk1 = byr_map.raw(byr_map.int_u8())
		self._unk2 = byr_map.raw(byr_map.int_u8())
		self.color_data = byr_map.arr_int_u8(4)
		self._unk3 = byr_map.int_u32()
		self._unk4 = byr_map.int_u32()
		self._unk5 = byr_map.int_u32()
		self._unk6 = byr_map.int_u32()
		self._unk7 = byr_map.int_u8()
		self._unk8 = byr_map.int_u8()
		self.size_1 = byr_map.float()
		self.size_2 = byr_map.float()
		self._unk9 = byr_map.int_u32()
		self._unk10 = byr_map.float()
		self.flag1 = byr_map.int_u8()
		self.flag2 = byr_map.int_u8()
		self._unk11 = byr_map.int_u32()
		self.lvl_goal = byr_map.raw(byr_map.int_u32())
		self.lvl_disc = byr_map.raw(byr_map.int_u32())
		self.some_list = byr_map.l_uint32(byr_map.int_u32())
		self._unk12 = byr_map.raw(32)
		self.color_data = byr_map.arr_int_u8(4)
		self._unk13 = byr_map.int_u32()
		self._unk14 = byr_map.int_u8()
		self._unk15 = byr_map.int_u32()
		self._unk16 = byr_map.raw(12)
		self._unk17 = byr_map.arr_float(3)
		self.color_data2 = byr_map.arr_int_u8(4)
		self.flag3 = byr_map.int_u8()
		self._unk18 = byr_map.int_u32()
		self._unk19 = byr_map.arr_float(4)
		self.color_data3 = byr_map.arr_int_u8(4)
		self.flag4 = byr_map.int_u8()
		self._unk20 = byr_map.int_u32()
		self._unk21 = byr_map.raw(8)
		self._unk22 = byr_map.int_u8()
		self._unk23 = byr_map.int_u32()
		self._unk24 = byr_map.int_u32()
		self._unk25 = byr_map.float()
		self._unk26 = byr_map.float()
		self._unk27 = byr_map.raw(8)
		self.sky1_path = byr_map.raw(byr_map.int_u32())
		self.sky2_path = byr_map.raw(byr_map.int_u32())
		self.glow_path = byr_map.raw(byr_map.int_u32())
		self.star_path = byr_map.raw(byr_map.int_u32())
		self.color_data4 = byr_map.arr_int_u8(4)
		self.color_data5 = byr_map.arr_int_u8(4)
		self._unk28 = byr_map.int_u32()
		self._unk29 = byr_map.int_u32()
		self._unk30 = byr_map.int_u32()
		self._unk31 = byr_map.int_u32()
		self._unk32 = byr_map.int_u32()
		self._unk33 = byr_map.int_u32()
		self._unk34 = byr_map.int_u32()
		self._unk35 = byr_map.int_u32()
		self._unk36 = byr_map.int_u32()
		self._unk37 = byr_map.int_u32()
		self._unk38 = byr_map.l_uint32(4)
		#self._unk23 = byr_map.int_u32()

		print( self._unk38, byr_map.raw(16).hex(), filename  )