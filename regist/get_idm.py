    clf = nfc.ContactlessFrontend('usb')
    tag = clf.connect(rdwr={'on-connect': lambda tag: False})

    print(tag)
    #print(' \n '.join(tag.dump()))

    idm, pmm = tag.polling(system_code=0xfe00)
    tag.idm, tag.pmm, tag.sys = idm, pmm, 0xfe00

    service_code = [nfc.tag.tt3.ServiceCode(106, 0x0b)]
    bc_id   = [nfc.tag.tt3.BlockCode(0)]
    bc_name = [nfc.tag.tt3.BlockCode(1)]
    bc_schoolid = [nfc.tag.tt3.BlockCode(2)]

    student_id_data = tag.read_without_encryption(service_code, bc_id)
    name_data = tag.read_without_encryption(service_code, bc_name)
    school_data = tag.read_without_encryption(service_code, bc_schoolid)

    student_id = student_id_data.decode('utf-8')

    student_id = str(student_id)
    print(len(student_id))
    student_id_sub = student_id[4:8]
    
    if student_id_sub == "0701":
        student_id = student_id[8:14]
    else:
        student_id = student_id[4:12]
 
    name = name_data.decode('utf-8')
    print(student_id)

    school_id = school_data.decode('utf-8')
    school_id = int(school_id[0:8])
    print(school_id)

    idm = binascii.hexlify(tag.identifier).upper()
    idm = idm.decode()

    return student_id,idm,school_id