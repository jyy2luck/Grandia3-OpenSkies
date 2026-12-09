#pragma once

inline const char* game_boot_path(int disc) {
#ifdef GR3_JP_ZH
    return disc == 2 ? "cdrom0:\\SLPM_659.77;1" : "cdrom0:\\SLPM_659.76;1";
#else
    return disc == 2 ? "cdrom0:\\SLUS_213.45;1" : "cdrom0:\\SLUS_213.34;1";
#endif
}
