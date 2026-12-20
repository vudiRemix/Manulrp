Шейдеры entity для 26.3+ (ItemsAdder: кастомная броня и player_model), перенесены на новый синтаксис 26.3 (#include, layout(location), OIT).
Оверлеи ia_overlay_26_3_plus (формат 89+) и ia_overlay_26_4_plus (98+), стоят последними в pack.mcmeta.
После пересборки пака из ItemsAdder: python3 patches/26x-shaders/add_overlays.py <старый.zip> resourcepack.zip (из корня репо).
