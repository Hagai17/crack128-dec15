import os
from math import gcd,isqrt

# Product of all primes <= 20000 (little-endian bytes, hex) and those primes
# (uint16 little-endian, hex). Batch trial division: for a group of inputs,
# P mod (product of the group) reduced mod each input gives, via gcd, every
# prime factor <= 20000 of that input in a few C-level big-int operations.
_P=int.from_bytes(bytes.fromhex(
"f28f1ff6566121414e2e4ff0a5aedaf8f9f653af96bba3bf637fbb56c8ec9319ac4e17d536c805a8eaae7546688ce232135d"
"2ad0a81b8180f94900ef8bb202c23785dbec0f30b89445380dd676ae5a38de3b23b599cfd91000a0520d9ac2da3e38763c4b"
"9a35a1053c1517f2d1d21ef01e24844a6a454ec9e0e330d4fbac87df0fabab532b6b165064ca1c246443cdca5b371d304824"
"15c32114b77ac4c878348c00e638edd2dd5394873853b7eeb12213f158b8c9ee10104e34d94da22a314ae5ad07b6ebda4ddc"
"9438448dc80acd143a54514bd4b0696acd3204aafdaffa23a86873e3c319943fc7770f51740ea04e520fe1fc55b25ac2d36a"
"a9cff528c571c5dc333eaf4fbb6b6b5b3ab5650b42c6da6bab46276bd1a7f3736263d67c029dcb289cbeef0cb3d3426a804e"
"542a6253b34c7c87bca910b866edd4221b713b17e54023835b53ea60fad87dfd230e88a39d19084bfe8392ce9db3b1107e04"
"22e08f46625ec5752c5dd6f773cb37ae350fa5974376f06853e2b0e20e55cb996ede6f38f462ce9386b3f81fd7243a89afea"
"c0f9fe96f3e54c70c57d18ad443d04c958d9523a0e685d40105b1e84a740104ea2ebde32e79a467dd86360fb6bf0fbe6939e"
"f10d043071afb0158e0f16ad3f48db04e465681cff5e52a5a2294fd969fa07f73f775bd0ab04ddff446c52922252d3165884"
"8d65256c334d2c6ce52b70fe1432eb0cebb45007592de16fcbcf1d324d0c06cc79b977de20fe5822e2452ab70bf58fd639bd"
"921fe066a0d2527d69653d58e53b18e23a4ebf041efddafa55ee6742adf326a630708320da95fb8a6713f6ba4adfe334e1bd"
"538613670f36c9963dbb006ab7da9959779a5778c76cc62fce323ea84b689d3e47e4504af7623aa73648aa2fb56c8eb40d7d"
"b05b7d4c2e6e545ba0da71ee3e2a1dfb62c9ac900cde0b5f148f47e9939d2ea2242fa337d1df404534ae0fa4fdf7aa3b173b"
"fbc557a72648fca5e8c9cabf795ff9c1dddeb5a4d3b8de7672f2ab709120dd147ca51599df0ae9f57da859fd9437c5590d40"
"8f477264b55ca5a7cfb61f4085b6a4ce0394d761e903597036a92cbfb50a0181484e187e87b43b443af371821036b38b5462"
"13d6cbfc620ece13450f6e5bc756689c2a755e096c01aa7913b0f221ddf8da53594da6950bc337bc0018fdd1c1fbe18d98d7"
"fbae6a6b7482b91c97c4ccfa23ff776ee38b9078ded756bdddb1f4f8de83d534e0e79203c7debeee1e8252c31f3f4d2a287c"
"b57c7184659987e76698f65fe50b6f103e0715b4e31b8907f0ca863b53e0bd54761711165320785fc7617af84ecb4de8a26f"
"a5fc1289ca7af4197f79707a31de287f79758ae14cc108086b1e214849b2def07e605cfd1081403ea9d77796a476685afec3"
"319018d6e58ab07d57de1555592fcc7f2c21ca1751ef9eb8a61e0107d47ecc7f4512c8453bea67d39d125c1cdef01bd14b79"
"66abf8acf8bda637b531431089f8919eb4acc4096bbe3a675f34cf30995a5f65e660b109876dcfed7915ec83de833d4d8f1b"
"e220afda6b873fc98b435bfc948485180e688a90e4d65c6c13890e170388484e4c11c05acf1615c0578eed023c6762561e9f"
"9f418df57c8de6904bfda2aa2c86b6b5486354763a2b439fd24d0e1ead2653660236b1a9452dc4ddc594484d114bc90eaa57"
"2a2878f4019414b39bc2eb2fcf9f9de4039a11173d109dcb77a3587b009d1aed660724cb3b40ff22249ac6f39f234a9a3742"
"0f936f4b9d0a8d5eae82f08da29b31048c8a363745a1a2ce23a4ab71b37a270a65afb69ff00069af4b4935d3910c705e973b"
"21a0695c24b38f1e969e882bd57b66c0c96825d04c451478538a5fc3aa1b5da16b2be07b82befd26b30c4b5d34e4e7fff30c"
"0208a90f8f0114d35a08baae179b4c35f6374ee0f6f68300d2a87a8a8e7fba689f5c93cc968ab33707b13f840b758c0331be"
"c348cf923efe98677165359cd8c1730daff274376aed9186f45c846a8103d6d94fa29c7ad16d0e1f892f0cfb03c601673757"
"acf5c4bc95b88d36132393d1f4fd08d036b8c713e310028ab4a20327cde3304fe19c7bccd87b4e65ca9eeee92e559e360a8b"
"e45c7b56b4910cf748d05b7dd6c232bd84826b6082fd755e89f599a34bc1d75a8eff817504ed1c3bca4c1c909fc27b4ced86"
"c3b96aa7b40ef2fab1c7ba57419eed10a3c20b7feb3ad0220569ca2efa73d8cadb60a5d076e608e02d39e33ea005995e9c52"
"d6a023212a91dd6ba39234d0fdec28df4a7180840739b2e7f1b07d381d876dff797b695e39dea5ee941167156e948350abef"
"8667d78ff5dfc40c7d418ec15bae17f0bd27f38ebb611c2611c3b2913ec14d0df42c1977a47ea753a7ce1e158b11b150f103"
"5d5edddc4548b602997a5f0e7d9535c5a31c54c1b5c338c2bd44d04aa802357d5b93c7dddaeb50a8527f6a820539f3bfc698"
"392d5de6e369ff28251a679bc7d97333f61361f4f7425305e0d4cd29f12551fffaa8b06e1856fc662765c34389a99b36ecb8"
"8da30a3999301b7075f5ee3c8ba79438ef7e1f8b57e1d84e7a462c13b5796b80f66dd124454e5af34ae40d9f574923973c97"
"68cd342d0c90f2a63909bc630a84e4e665e0bb91fa6b4d8782c04c1b2e76403cced050d4bfdfe72679a1ae201de7714a6f78"
"f538f7fcb5ad7d0134a012faaa4a3683c17f941244132df9f7cde2fcc676cc4e2eebe266f01fc4261832943b2eb11ead7e4f"
"70c8a7d1e1d8e59c01d9f5837f081eed902edb2f36ff401bb1e197c876dffbad08e5814f321423fa970e2bde44250e78bbd5"
"ef1a01267f224aede58635e52f2915315f99d2235ebd81a2c3b850a5f89b8b22154854b334323e4ce6c6da7378246d272b72"
"7000673700ce96217e8692b2d7463b0d4860ec746f425a83123f0771a58049edc51d5e6c845d176b0508b3608c441b841b3f"
"0973af84f0c5f1355f0a2a00ea79f9ff256ebd757ff1dc928d1255b250872e9daaac04a55c9468dab8a819ea197d8556e7bc"
"affea5b707e7659a4f6439ec8b2b03ea7dea8e152c4bd0d3e46480d040163386ba777ef2566958f963310230674f5ce82c91"
"a6b6658c7502d4234aaeb505263e03872575a98265c16efb0f5427d474d5b804d4604784391f05d57c27ed8961b60075cfe0"
"2fb7b20829f7016ac43ad7a9fe19f054017c1109c2068577fe83880cf473b27dc6c810b140deecfb7e2b9dd7b0ef727623ab"
"ce77ebe5ee3797e6e3dde6c9ae740084e9ea3d12ae8fdd803c924d956c6871401b16dc8ecd4fe6acbffb7c73b2cbde11f354"
"327d88d7dd6c64e7d5fe2854e30617bc510b25f2445fd265ecc82a1bbcbebeb8a59e292c962edf1edcbad3dae3dc7505fb92"
"5385e27802ac920812a30ca3d29bba832659fc1de96a74b0fa1618fc3c954f0d48ff4ca79f6681d3fad09ed735ef899d10ad"
"8cc9c0fbbeac96a231aabf926f25cb691f35069079d8d2ebb33d79755477a72bc352810e74312ede3832ff7bb21cda175e87"
"4011b1a805871fc1a31484d35406b7a75e8b7db46ec3a0f4cb1a696703065249e723e31419423b617441fb138c2c161ae9e7"
"ca9b62b3bf8f44be19cac539bacd4b0c63494c6af0eda4caa403df31f0c09153d0e4c4fa4ecaff0396421567fc363b370ca1"
"061f1fc53f7f68158df673d7ed667b30542e7e19b43c96d3fde05fd4c0ff5698770d621519161f688adfea261e957a9716b0"
"05fda20ce922c1692f868b92d755102043f517557259cbc704068a774c776c1bb5d2ec5c73fcfd8dd9f0090a5ab61334f863"
"8454a591609a61000af57f53c513c0ed68bef35928edcb877869c5674865cbd33d6101ccf07f968a12a36042118f66617ae5"
"1eecd54e948c14cc8416f03afe5a9fe784fc65db9229eaf2d3b138c3efd7b50cf2bea66b1e79d601ad5ab58d1b97118a6154"
"6a55695092f792922dcfbb5c3c678915522deef987578cdc4c20e74f344b1fc40c28c3cd689eebabb2aaeb53552dfdb2b718"
"45b379c3b0b5fd0f73b0ec9fb00ac6b88bdce39fa28836a6107c46c45b2914ea2f10d43361024bb39608f2ceaac41531d241"
"d78c09fc3f5ebd10b5dcc1d9a5d2a93a7f4f55604eecac95b4d9ee6e203724b4a695292c22328ee350188dd5b3370cf209c3"
"954f24ebed8fbfa78c25e4e060ba4ffd792f60aa692fc42acae5a63a81d68a3bec2fc5e8945a379036d196293f91d012814a"
"f5fd6f3b010f23dec957260d50d89c105b3b52e2f71f36105c8f2e8c05e41d64aae6d0fbd9dcf688558cdf98125e5d89fc14"
"af0a6e39613f17e03504448f5447333b86a3ae6a36ce88756f662a00f8eb789bad86387a3e80d2baf4f904bd192a5c4309cf"
"e49b825f72c3ba9d81fcec73978902a7dff4468d7600af39ddbc577050b643af05c56dfd8c39fd7f5cef8cc78e98fe11f4fa"
"cb4b375b3771d9507f6238cc2701c94ec2a0d1b7ec332b8c2d57a040d8a291d082619f719886b4c341e68f7302b8dc523afe"
"6e35fa09eef6933afc7b6248b622f19c4a4e88008c567469f6d9ae9fc716f69d1403d41a7feddd40986760df2b5da61bbf87"
"1931364ff7e1a86bdf1763debb1215edc3bed0d5a69edc69983bb03123e41f74709fe9c57220b35d36cf1478715a5fdb4cab"
"96f5d74ad2679837f5c11a964b48eaf40a4e03e0086ec3995de0f839983a63307398a0a015bdde2da8e3f9021fdcfaf11522"
"b6d30289d112bbe2413d9383a6c26f7edfdd21555627aa1f9902349a83c1b978e68a992fa6dbda6f144aa244a3bd3a299ed1"
"d21192ea4087202d1f2debba409bc35c7c3b309f586860658b795d2590d26787d8550ef59d90ff3d529cf66f1719bb5161fc"
"0108c4f877ef363e86df5a7f46dd42551c59233d0d340599f8ef54ff5e567d74727bb856fa83a90d440f08af4b4131dd7ce5"
"d093fd4d9e21d72f14db222730fc98f666436317a55d3fa82350914613f0cd3a17ad7294717d3b5ed06d364172345a874b0a"
"490bb1c7d9aae088a5b951b8eae41bfd86fff5c07d20"),"little")
_PRIMES=tuple(memoryview(bytes.fromhex(
"02000300050007000b000d001100130017001d001f00250029002b002f0035003b003d004300470049004f00530059006100"
"650067006b006d0071007f00830089008b00950097009d00a300a700ad00b300b500bf00c100c500c700d300df00e300e500"
"e900ef00f100fb00010107010d010f01150119011b0125013301370139013d014b0151015b015d01610167016f0175017b01"
"7f0185018d0191019901a301a501af01b101b701bb01c101c901cd01cf01d301df01e701eb01f301f701fd0109020b021d02"
"23022d02330239023b0241024b025102570259025f02650269026b0277028102830287028d0293029502a102a502ab02b302"
"bd02c502cf02d702dd02e302e702ef02f502f9020103050313031d0329032b03350337033b033d034703550359035b035f03"
"6d037103730377038b038f039703a103a903ad03b303b903c703cb03d103d703df03e503f103f503fb03fd03070409040f04"
"19041b04250427042d043f044304450449044f0455045d04630469047f0481048b0493049d04a304a904b104bd04c104c704"
"cd04cf04d504e104eb04fd04ff04030509050b051105150517051b05270529052f05510557055d056505770581058f059305"
"950599059f05a705ab05ad05b305bf05c905cb05cf05d105d505db05e705f305fb0507060d06110617061f0623062b062f06"
"3d064106470649064d06530655065b06650679067f06830685069d06a106a306ad06b906bb06c506cd06d306d906df06f106"
"f706fb06fd06090713071f072707370745074b074f0751075507570761076d07730779078b078d079d079f07b507bb07c307"
"c907cd07cf07d307db07e107eb07ed07f70705080f081508210823082708290833083f0841085108530859085d085f086908"
"710883089b089f08a508ad08bd08bf08c308cb08db08dd08e108e908ef08f508f908050907091d09230925092b092f093509"
"430949094d094f09550959095f096b0971097709850989098f099b09a309a909ad09c709d909e309eb09ef09f509f709fd09"
"130a1f0a210a310a390a3d0a490a570a610a630a670a6f0a750a7b0a7f0a810a850a8b0a930a970a990a9f0aa90aab0ab50a"
"bd0ac10acf0ad90ae50ae70aed0af10af30a030b110b150b1b0b230b290b2d0b3f0b470b510b570b5d0b650b6f0b7b0b890b"
"8d0b930b990b9b0bb70bb90bc30bcb0bcf0bdd0be10be90bf50bfb0b070c0b0c110c250c2f0c310c410c5b0c5f0c610c6d0c"
"730c770c830c890c910c950c9d0cb30cb50cb90cbb0cc70ce30ce50ceb0cf10cf70cfb0c010d030d0f0d130d1f0d210d2b0d"
"2d0d3d0d3f0d4f0d550d690d790d810d850d870d8b0d8d0da30dab0db70dbd0dc70dc90dcd0dd30dd50ddb0de50de70df30d"
"fd0dff0d090e170e1d0e210e270e2f0e350e3b0e4b0e570e590e5d0e6b0e710e750e7d0e870e8f0e950e9b0eb10eb70eb90e"
"c30ed10ed50edb0eed0eef0ef90e070f0b0f0d0f170f250f290f310f430f470f4d0f4f0f530f590f5b0f670f6b0f7f0f950f"
"a10fa30fa70fad0fb30fb50fbb0fd10fd30fd90fe90fef0ffb0ffd0f03100f101f10211025102b1039103d103f1051106910"
"731079107b1085108710911093109d10a310a510af10b110bb10c110c910e710f110f310fd1005110b11151127112d113911"
"4511471159115f11631169116f11811183118d119b11a111a511a711ab11c311c511d111d711e711ef11f511fb110d121d12"
"1f12231229122b12311237124112471253125f127112731279127d128f129712af12b312b512b912bf12c112cd12d112df12"
"fd1207130d13191327132d1337134313451349134f1357135d13671369136d137b13811387138b13911393139d139f13af13"
"bb13c313d513d913df13eb13ed13f313f913ff131b1421142f1433143b1445144d1459146b146f14711475148d1499149f14"
"a114b114b714bd14cb14d514e314e71405150b15111517151f15251529152b1537153d154115431549155f15651567156b15"
"7d157f1583158f15911597159b15b515bb15c115c515cd15d715f715071609160f161316151619161b162516331639163d16"
"45164f16551669166d166f167516931697169f16a916af16b516bd16c316cf16d316d916db16e116e516eb16ed16f716f916"
"09170f1723172717331741175d17631777177b178d1795179b179f17a517b317b917bf17c917cb17d517e117e917f317f517"
"ff17071813181d18351837183b18431849184d1855186718711877187d187f1885188f189b189d18a718ad18b318b918c118"
"c718d118d718d918df18e518eb18f518fd1815191b19311933194519491951195b1979198119931997199919a319a919ab19"
"b119b519c719cf19db19ed19fd19031a051a111a171a211a231a2d1a2f1a351a3f1a4d1a511a691a6b1a7b1a7d1a871a891a"
"931aa71aab1aad1ab11ab91ac91acf1ad51ad71ae31af31afb1aff1a051b231b251b2f1b311b371b3b1b411b471b4f1b551b"
"591b651b6b1b731b7f1b831b911b9d1ba71bbf1bc51bd11bd71bd91bef1bf71b091c131c191c271c2b1c2d1c331c3d1c451c"
"4b1c4f1c551c731c811c8b1c8d1c991ca31ca51cb51cb71cc91ce11cf31cf91c091d1b1d211d231d351d391d3f1d411d4b1d"
"531d5d1d631d691d711d751d7b1d7d1d871d891d951d991d9f1da51da71db31db71dc51dd71ddb1de11df51df91d011e071e"
"0b1e131e171e251e2b1e2f1e3d1e491e4d1e4f1e6d1e711e891e8f1e951ea11ead1ebb1ec11ec51ec71ecb1edd1ee31eef1e"
"f71efd1e011f0d1f0f1f1b1f391f491f4b1f511f671f751f7b1f851f911f971f991f9d1fa51faf1fb51fbb1fd31fe11fe71f"
"eb1ff31fff1f11201b201d20272029202d20332047204d2051205f2063206520692077207d208920a120ab20b120b920c320"
"c520e320e720ed20ef20fb20ff200d2113213521412149214f2159215b215f2173217d21852195219721a121af21b321b521"
"c121c721d721dd21e521e921f121f521fb21032209220f221b22212225222b22312239224b224f2263226722732275227f22"
"8522872291229d229f22a322b722bd22db22e122e522ed22f722032309230b23272329232f23332335234523512353235923"
"63236b2383238f239523a723ad23b123bf23c523c923d523dd23e323ef23f323f92305240b241724192429243d2441244324"
"4d245f2467246b2479247d247f2485249b24a124af24b524bb24c524cb24cd24d724d924dd24df24f524f724fb2401250725"
"13251925272531253d2543254b254f25732581258d25932597259d259f25ab25b125bd25cd25cf25d925e125f725f9250526"
"0b260f2615262726292635263b263f264b2653265926652669266f267b26812683268f269b269f26ad26b326c326c926cb26"
"d526dd26ef26f52617271927352737274d27532755275f276b276d27732777277f2795279b279d27a727af27b327b927c127"
"c527d127e327ef27032807280d2813281b281f28212831283d283f28492851285b285d28612867287528812897289f28bb28"
"bd28c128d528d928db28df28ed28f728032905291129212923293f2947295d29652969296f297529832987298f299b29a129"
"a729ab29bf29c329d529d729e329e929ed29f329012a132a1d2a252a2f2a4f2a552a5f2a652a6b2a6d2a732a832a892a8b2a"
"972a9d2ab92abb2ac52acd2add2ae32aeb2af12afb2a132b272b312b332b3d2b3f2b4b2b4f2b552b692b6d2b6f2b7b2b8d2b"
"972b992ba32ba52ba92bbd2bcd2be72beb2bf32bf92bfd2b092c0f2c172c232c2f2c352c392c412c572c592c692c772c812c"
"872c932c9f2cad2cb32cb72ccb2ccf2cdb2ce12ce32ce92cef2cff2c072d1d2d1f2d3b2d432d492d4d2d612d652d712d892d"
"9d2da12da92db32db52dc52dc72dd32ddf2d012e032e072e0d2e192e1f2e252e2d2e332e372e392e3f2e572e5b2e6f2e792e"
"7f2e852e932e972e9d2ea32ea52eb12eb72ec12ec32ecd2ed32ee72eeb2e052f092f0b2f112f272f292f412f452f4b2f4d2f"
"512f572f6f2f752f7d2f812f832fa52fab2fb32fc32fcf2fd12fdb2fdd2fe72fed2ff52ff92f01300d302330293037303b30"
"553059305b306730713079307d30853091309530a330a930b930bf30c730cb30d130d730df30e530ef30fb30fd3003310931"
"1931213127312d313931433145314b315d31613167316d3173317f31913199319f31a931b131c331c731d531db31ed31f731"
"ff310932153217321d322932353259325d3263326b326f32753277327b328d3299329f32a732ad32b332b732c932cb32cf32"
"d132e932ed32f332f932073325332b332f333533413347335b335f3367336b33733379337f338333a133a333ad33b933c133"
"cb33d333eb33f133fd3301340f34133419341b343734453455345734633469346d3481348b34913497349d34a534af34bb34"
"c934d334e134f134ff34093517351d352d3533353b354135513565356f35713577357b357d3581358d358f3599359b35a135"
"b735bd35bf35c335d535dd35e735ef3505360736113623363136353637363b364d364f365336593661366b366d368b368f36"
"ad36af36b936bb36cd36d136e336e936f7360137033707371b373f37453749374f375d37613775377f378d37a337a937ab37"
"c937d537df37f137f337f73705380b38213833383538413847384b38533857385f3865386f3871387d388f389938a738b738"
"c538c938cf38d538d738dd38e138e338ff3801391d392339253929392f393d3941394d395b396b3979397d3983398b399139"
"95399b39a139a739af39b339bb39bf39cd39dd39e539eb39ef39fb39033a133a153a1f3a273a2b3a313a4b3a513a5b3a633a"
"673a6d3a793a873aa53aa93ab73acd3ad53ae13ae53aeb3af33afd3a033b113b1b3b213b233b2d3b393b453b533b593b5f3b"
"713b7b3b813b893b9b3b9f3ba53ba73bad3bb73bb93bc33bcb3bd13bd73be13be33bf53bff3b013c0d3c113c173c1f3c293c"
"353c433c4f3c533c5b3c653c6b3c713c853c893c973ca73cb53cbf3cc73cd13cdd3cdf3cf13cf73c033d0d3d193d1b3d1f3d"
"213d2d3d333d373d3f3d433d6f3d733d753d793d7b3d853d913d973d9d3dab3daf3db53dbb3dc13dc93dcf3df33d053e093e"
"0f3e113e1d3e233e293e2f3e333e413e573e633e653e773e813e873ea13eb93ebd3ebf3ec33ec53ec93ed73edb3ee13ee73e"
"ef3eff3e0b3f0d3f373f3b3f3d3f413f593f5f3f653f673f793f7d3f8b3f913fad3fbf3fcd3fd33fdd3fe93feb3ff13ffd3f"
"1b40214025402b4031403f40434045405d40614067406d4087409140a340a940b140b740bd40db40df40eb40f740f9400941"
"0b41114115412141334135413b413f41594165416b4177417b419341ab41b741bd41bf41cb41e741ef41f341f94105420742"
"19421f42234229422f424342534255425b42614273427d42834285428942914297429d42b542c542cb42d342dd42e342f142"
"07430f431f43254327433343374339434f43574369438b438d439343a543a943af43b543bd43c743cf43e143e743eb43ed43"
"f143f94309440b441744234429443b443f4445444b4451445344594465446f4483448f44a144a544ab44ad44bd44bf44c944"
"d744db44f944fb440545114513452b4531454145494553455545614577457d457f458f45a345ad45af45bb45c745d945e345"
"ef45f545f745014603460946134625462746334639463d46434645465d4679467b467f4681468b468d469d46a946b146c746"
"c946cf46d346d546df46e546f94605470f471747234729472f47354739474b474d4751475d476f4771477d47834787478947"
"9947a547b147bf47c347cb47dd47e147ed47fb47014807480b48134819481d4831483d484748554859485b486b486d487948"
"97489b48a148b948cd48e548ef48f74803490d4919491f492b4937493d4945495549634969496d4973499749ab49b549d349"
"df49e149e549e749034a0f4a1d4a234a394a414a454a574a5d4a6b4a7d4a814a874a894a8f4ab14ac34ac54ad54adb4aed4a"
"ef4a074b0b4b0d4b134b1f4b254b314b3b4b434b494b594b654b6d4b774b854bad4bb34bb54bbb4bbf4bcb4bd94bdd4bdf4b"
"e34be54be94bf14bf74b014c074c0d4c0f4c154c1b4c214c2d4c334c4b4c554c574c614c674c734c794c7f4c8d4c934c994c"
"cd4ce14ce74cf14cf34cfd4c054d0f4d1b4d274d294d2f4d334d414d514d594d654d6b4d814d834d8d4d954d9b4db14db34d"
"c94dcf4dd74de14ded4df94dfb4d054e0b4e174e194e1d4e")).cast("H"))
_B2=20000*20000
_MAGIC=(2,325,9375,28178,450775,9780504,1795265022)

def is_prime(n):
    # Deterministic strong Miller-Rabin for n < 2^64 (size-adapted base sets;
    # the 7-base set is proven for the full range). The base sets are proven
    # for every n in their range, so no small-prime trial division is needed
    # first -- and callers only pass cofactors with no prime factor <= 20000,
    # for which that loop could never fire anyway.
    if n<2:
        return False
    if n%2==0:
        return n==2
    if n<4759123141:
        bases=(2,7,61) if n>=9080191 else ((31,73) if n>=1373653 else (2,3))
    elif n<2152302898747:
        bases=(2,3,5,7,11)
    elif n<3474749660383:
        bases=(2,3,5,7,11,13)
    else:
        bases=_MAGIC
    d=n-1
    s=(d&-d).bit_length()-1
    d>>=s
    for a in bases:
        a%=n
        if a==0:
            continue
        x=pow(a,d,n)
        if x==1 or x==n-1:
            continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:
                break
        else:
            return False
    return True

def single_rho(n,c):
    # Plain Brent rho, used only as a fallback if a packed polynomial fails.
    while True:
        x=2
        r=1
        g=1
        while g==1:
            y=x
            q=1
            for i in range(r):
                x=(x*x+c)%n
                q=q*(y-x)%n
                if i&63==63:
                    g=gcd(q,n)
                    q=1
                    if g>1:
                        break
            if g==1:
                g=gcd(q,n)
            r<<=1
            if r>1<<23:
                break
        if 1<g<n:
            return g
        c+=1

def packed_rho(grp):
    # Brent rho on several moduli at once: the sequence X -> X^2+1 mod N
    # (N = product of the group) reduces mod each member to that member's
    # own rho sequence, so one Python loop advances the whole group.
    # Batch-gcd product of differences, unrolled 4 steps at a time.
    # Members drop out as they split; survivors continue with the reduced
    # modulus and the same Brent segment state.
    ms=[it[1] for it in grp]
    items=list(grp)
    splits=[]
    N=1
    for m in ms:
        N*=m
    X=2
    r=1
    while ms:
        Y=X
        Q=1
        rem=r
        since=0
        # Cap the gcd batch at 128: a larger batch saves one cheap gcd
        # but wastes on average half a batch of packed steps after the
        # collision it eventually detects.
        batch=64 if r<4096 else 128
        Xb=X
        while rem>0:
            if rem>=4:
                # Reduce Q every two steps instead of four: the extra mod
                # is cheaper than multiplying out a five-factor product
                # of full-size residues before reducing it (measured
                # ~5% faster inner loop on 310-bit packed moduli).
                X=(X*X+1)%N; d0=Y-X
                X=(X*X+1)%N; d1=Y-X
                Q=Q*d0*d1%N
                X=(X*X+1)%N; d2=Y-X
                X=(X*X+1)%N; d3=Y-X
                Q=Q*d2*d3%N
                rem-=4
                since+=4
            else:
                X=(X*X+1)%N
                Q=Q*(Y-X)%N
                rem-=1
                since+=1
            if since>=batch or rem==0:
                # One gcd against the whole packed modulus gates the
                # per-member gcds: almost every batch is coprime, and a
                # prime dividing both Q and N must divide some member,
                # so a coprime batch provably contains no split.
                found=[]
                if gcd(Q,N)>1:
                    for i,m in enumerate(ms):
                        g=gcd(Q%m,m)
                        if g>1:
                            found.append((i,g))
                Q=1
                since=0
                if found:
                    remove=set()
                    for i,g in found:
                        m=ms[i]
                        if g==m:
                            # Both factors collided in one batch: backtrack
                            # this member step by step from the batch start.
                            x=Xb%m
                            y=Y%m
                            g=1
                            for _ in range(300):
                                x=(x*x+1)%m
                                g=gcd(x-y,m)
                                if g>1:
                                    break
                        if g<=1 or g>=m:
                            g=single_rho(m,7)
                        splits.append((items[i],g))
                        remove.add(i)
                    if len(remove)==len(ms):
                        ms=[]
                        break
                    ms=[m for i,m in enumerate(ms) if i not in remove]
                    items=[it for i,it in enumerate(items) if i not in remove]
                    N=1
                    for m in ms:
                        N*=m
                    X%=N
                    Y%=N
                Xb=X
        r<<=1
        if r>1<<23:
            for it,m in zip(items,ms):
                splits.append((it,single_rho(m,11)))
            break
    return splits

def solve(nums):
    uniq=list(dict.fromkeys(nums))
    outs={n:[] for n in uniq}
    items=[]  # [output list, remaining cofactor, multiplicity]
    # Inputs below 2 have no prime factors; keep them out of the batch
    # product (a 0 would make the group product 0 and the reduction crash).
    todo=[n for n in uniq if n>1]
    # Batch trial division by all primes <= 20000, 16 inputs at a time.
    for gi in range(0,len(todo),16):
        grp=todo[gi:gi+16]
        N=1
        for n in grp:
            N*=n
        R=_P%N
        for n in grp:
            g=gcd(n,R%n)
            m=n
            fac=outs[n]
            if g>1:
                gg=g
                for p in _PRIMES:
                    if p*p>gg:
                        break
                    if gg%p==0:
                        while m%p==0:
                            fac.append(p)
                            m//=p
                        while gg%p==0:
                            gg//=p
                        if gg==1:
                            break
                if gg>1:
                    while m%gg==0:
                        fac.append(gg)
                        m//=gg
            if m>1:
                items.append([fac,m,1])
    # Every remaining cofactor has all prime factors > 20000, so a cofactor
    # <= 20000^2 is prime; larger ones get square/cube checks, Miller-Rabin,
    # and packed rho in groups of five (largest first).
    while items:
        comps=[]
        rest=[]
        for out,m,mult in items:
            if m<=_B2:
                out.extend([m]*mult)
                continue
            s=isqrt(m)
            if s*s==m:
                rest.append([out,s,mult*2])
                continue
            t=round(m**(1/3))
            if t*t*t==m:
                rest.append([out,t,mult*3])
                continue
            if is_prime(m):
                out.extend([m]*mult)
            else:
                comps.append([out,m,mult])
        items=rest
        if not comps:
            continue
        comps.sort(key=lambda it:-it[1])
        for gi in range(0,len(comps),5):
            for (out,m,mult),d in packed_rho(comps[gi:gi+5]):
                items.append([out,d,mult])
                items.append([out,m//d,mult])
    for n in uniq:
        outs[n].sort()
    return [outs[n] for n in nums]

def main():
    indir=os.environ.get("MAKEFUN_INPUT_DIR","/input")
    outdir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    try:
        names=sorted(f for f in os.listdir(indir) if f.endswith(".in"))
        with open(os.path.join(indir,names[0]),"rb") as fh:
            data=fh.read()
        outpath=os.path.join(outdir,names[0][:-3]+".out")
    except Exception:
        import sys
        data=sys.stdin.buffer.read()
        outpath=None
    vals=list(map(int,data.split()))
    if not vals:
        return
    nums=vals[1:1+vals[0]]
    text="\n".join(" ".join(map(str,fac)) for fac in solve(nums))+"\n"
    if outpath is None:
        import sys
        sys.stdout.write(text)
    else:
        try:
            with open(outpath,"w") as fh:
                fh.write(text)
        except FileNotFoundError:
            os.makedirs(outdir,exist_ok=True)
            with open(outpath,"w") as fh:
                fh.write(text)

main()
