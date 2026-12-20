import zipfile,json,sys,shutil
src,dst=sys.argv[1],sys.argv[2]
add={
 'ia_overlay_26_3_plus/assets/minecraft/shaders/core/entity.fsh':open('patches/26x-shaders/entity_26_3.fsh','rb').read(),
 'ia_overlay_26_3_plus/assets/minecraft/shaders/core/entity.vsh':open('patches/26x-shaders/entity_26_3.vsh','rb').read(),
 'ia_overlay_26_4_plus/assets/minecraft/shaders/core/entity.fsh':open('patches/26x-shaders/entity_26_4.fsh','rb').read(),
 'ia_overlay_26_4_plus/assets/minecraft/shaders/core/entity.vsh':open('patches/26x-shaders/entity_26_4.vsh','rb').read(),
}
zi=zipfile.ZipFile(src)
meta=json.loads(zi.read('pack.mcmeta').decode('utf-8-sig'))
ents=meta['overlays']['entries']
assert not any(e['directory'].startswith('ia_overlay_26_3') for e in ents)
ents.append({"directory":"ia_overlay_26_3_plus","formats":[89,9999],"min_format":89,"max_format":9999})
ents.append({"directory":"ia_overlay_26_4_plus","formats":[98,9999],"min_format":98,"max_format":9999})
newmeta=json.dumps(meta,indent=2,ensure_ascii=False).encode()
with zipfile.ZipFile(dst,'w') as zo:
    for i in zi.infolist():
        data=zi.read(i.filename)
        if i.filename=='pack.mcmeta': data=newmeta
        zo.writestr(i,data,compress_type=i.compress_type)
    for n,b in add.items():
        zo.writestr(n,b,compress_type=zipfile.ZIP_DEFLATED)
print('ok',len(zi.infolist()))
