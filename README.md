# The smallest sorting network on 16 channels has 60 comparators: Lean proof, source archive

This archive holds the sources of a Lean 4 proof that every sorting network on 16 channels has at least 60 comparators. A network with 60 comparators was found by M. W. Green in 1969 (see Knuth, The Art of Computer Programming, vol. 3), so 60 is the smallest number. The theorem is `FIN.S16_eq_60` in the module `FIN.Main`. It uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.

The proof has 2,609,314 modules of our own; with those of Lean and Mathlib that it imports there are 2,620,632. All were compiled and then checked once more by Lean's kernel. nanoda 0.4.17, a separate checker written in Rust, accepted 2,620,621 of them. It stopped at its size limit on the other 11, which is no refusal. A version of nanoda with wider term numbers accepted 9 of these 11; the remaining 2 (`S14.CS.FactsSem` and `M2.B024.D208`) were checked by Lean's kernel only.

Not the whole proof but a part of it was compiled again from this archive. 6,757 modules were compiled from scratch, starting from Lean and the libraries only, each after everything it imports; among them are the statement, the network and the certificate for 11 channels with its checker. In a second test, 1,277 modules chosen at random from all families were compiled on top of the first build. All gave the first result again, with the same bytes, except for 100 modules that contain the path of their own source file: these have the same imports and the same constants with the same types and values.

## Files

26 files, about 186 GB; unpacked about 0.9 TB. They are the assets of [release v1.0](https://github.com/tejasvi/sorting-networks-s16-lean/releases/tag/v1.0). GitHub takes only files below 2 GiB, so the large files are cut into parts of 1,900,000,000 bytes (`FILE.tar.part001`, `FILE.tar.part002`, ...).

Start with `README.txt` in `S16_README_and_lists.tar`. To read the statement and the method you need only that file and `S16_sources.tar` (2 parts); the others hold the data that the modules read.

To put a file together, load all its parts into one folder; then

    python3 join.py PARTS.tsv FOLDER FILE.tar

It checks the sha256 of every part and of the whole file. By hand: `cat FILE.tar.part* > FILE.tar; sha256sum FILE.tar`. To unpack: `python3 unpack.py FOLDER 32 FILE.tar ...`; `S16_README_and_lists.tar` itself is an ordinary tar.

| file | parts | bytes | sha256 of the whole file |
|---|---|---|---|
| S16_README_and_lists.tar | 1 | 377,108,480 | `f6c4d57c57c945cd8b2b3a38e2f9fffdd84911e4fa7f598b67ed006dcbb33660` |
| S16_data_M1_01.tar | 5 | 8,742,082,560 | `1974fa34b9334cde1c856033415f0c48307c36c55a9e9d348db5f24005b840f5` |
| S16_data_M1_02.tar | 5 | 8,681,297,920 | `8ce8c7ee36b3270931afb145b2ea3a7170a297596f470c9a17f470d8ab39a861` |
| S16_data_M1_03.tar | 5 | 8,725,985,280 | `8885e38002840d62995b87caf36671112c444cdda41f9fbefdbfb656538fbb14` |
| S16_data_M1_04.tar | 5 | 8,654,694,400 | `65a9c42cca9eb1dfaf43bedecbde64b8d8de2da947a870930aee4e5caf37c557` |
| S16_data_M1_05.tar | 5 | 8,715,120,640 | `cbe91213e803de362c541291ab98ba353c01674ffdaca32a45b0e431c1986172` |
| S16_data_M1_06.tar | 5 | 8,670,248,960 | `1a05682273d20542939f10ff0c85d1c23fbf16ae37e155d1672668709f86b39c` |
| S16_data_M1_07.tar | 4 | 6,386,401,280 | `19745583826bca873949ac06bc02be24d7e7f085f75da8557a5acf64a7a80a2e` |
| S16_data_M2_01.tar | 5 | 8,542,730,240 | `8982f9db0ce77434531190219a67bc3ced88ba87809c6aa033de1e20df1cb7dd` |
| S16_data_M2_02.tar | 5 | 8,582,400,000 | `28936ccd94bc309f92ae51ab5bc37bd0b8b51eff83792a27c9a595bf41251820` |
| S16_data_M2_03.tar | 5 | 8,598,138,880 | `55e62675b7cd539be72555f8d3917d72f6ec11340c880b48747f0663707d2421` |
| S16_data_M2_04.tar | 5 | 8,590,694,400 | `8347a9ef98b8d61aae8d09e70d9d22e221bb088a05ad51f16564065d8f518d29` |
| S16_data_M2_05.tar | 5 | 8,591,872,000 | `7ff106f989fd20f440a175525dedf0165b293b0fa2c6f1c372c651a7acd6abfc` |
| S16_data_M2_06.tar | 5 | 8,575,262,720 | `59d64cc347e55168815b89687c348c80afe125c460b6ca6e3ffe75720e08b7d6` |
| S16_data_M2_07.tar | 5 | 8,565,882,880 | `287e3a96d860852f5fe8c368ece7352b993baecc57de15f809597b9a2c3e9b62` |
| S16_data_M2_08.tar | 5 | 8,587,018,240 | `e10509d3e730cb26ccb5f841f9f625c426ae3f5e2eb31b27306c3d3b6c82d817` |
| S16_data_M3M4K9_v2_01.tar | 5 | 9,236,090,880 | `5526315b8a63e54d15b8295e3670c48cacf958e5fcac821a95223d951a280af6` |
| S16_data_M3M4K9_v2_02.tar | 4 | 7,466,680,320 | `b1ce593ec909a812000718332572140c80df2fb7b80e90d7191e99e4b5592301` |
| S16_data_M3M4K9_v2_03.tar | 4 | 7,341,178,880 | `3efcc364165fe5ac1d4b9f45e9c233d17c2d3820eecb3f36ff336b4e66ddded3` |
| S16_data_M3M4K9_v2_04.tar | 3 | 5,598,986,240 | `74f782731fc2f178e70559563698f06531e13d137de72399dcbe0cc17dfdb947` |
| S16_data_M3M4K9_v2_05.tar | 5 | 8,842,670,080 | `d68138c9749222d5de96e72939ddc6276b4b5589c5dffca6e01e713c5e3fa8c1` |
| S16_data_M3M4K9_v2_06.tar | 4 | 6,166,528,000 | `ba330337cf72cd6413201a01345aa9429b50eaa627ad2ae138be8f1726aae7ff` |
| S16_data_M3M4K9_v2_07.tar | 4 | 5,995,786,240 | `4d049d02fa20cd3a313e073502901d2885831ee98dd3b1b7744be43977878402` |
| S16_data_S11_certificate_Harder_CC-BY-4.0.tar | 1 | 1,164,134,400 | `48b1d07e3d6c68b0e421b59ce61ae790599ee450c9b55a15c9e9d9b4a1c8f2f8` |
| S16_data_small_families.tar | 3 | 4,290,488,320 | `e0b7e7632faf0463cd3fe248aac818890b14439aeb037c03a2f91233124420af` |
| S16_sources.tar | 2 | 2,378,649,600 | `1d66a269e0d43fb799749ba1fb6a30512e94d8b967df0b02e88260c28b683f30` |

`FILES.tsv` has the same with md5, `PARTS.tsv` the size and sha256 of every part. Five of the files, not cut, are also in the Zenodo record [doi:10.5281/zenodo.25701150](https://doi.org/10.5281/zenodo.25701150).

## Licences

Lean sources, programs and scripts: Apache License 2.0. Data, tables and texts: Creative Commons Attribution 4.0. `LICENSE.md` says which files are under which licence. The certificate for 11 channels was converted from the one published by Jannis Harder ([Zenodo record 4108365](https://doi.org/10.5281/zenodo.4108365), CC BY 4.0).

Author: Tejasvi Singh Tomar, ORCID [0000-0003-4668-3639](https://orcid.org/0000-0003-4668-3639). This archive supplements the paper [doi:10.5281/zenodo.24156529](https://doi.org/10.5281/zenodo.24156529).
