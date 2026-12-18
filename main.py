import os
from math import gcd, isqrt

# Product of every prime <= 50000, embedded as a hex literal so the
# batch-gcd strip below never has to build it at runtime.
PRIMORIAL = 0x1195ea6ef49174e5ea2f9becd2f035ca9f361664faebe04d24c8d6d5e97e9788846e18a28c4ffbaf8723e09f26e1f1b304c9de31de55dd7168fa76df0712e20e199bf3da3192ab44164f914b13f87bb37ae7b3757345711836c31000647bfee0c98a3229aa0bda1345cd3df34604ef2b839e2c74a0708b71893c2069e92efb77b0610fc7a488440461def0820f541456b3828ce5038ad515920319e6279542b91e8b6db589dd91ad0f0971741726c9b2e0da81dfe80d195aae5b0a85bc26f1c56656a975be7989d4982ce2e2d8b4855f3f8e4e7c8ed6eeef9f996dbc7dbd461a205918e4c47602fa9b1e3f77ac46dc3fe18554f317908721bc8a0d7aff90bb8c476f2656cac5fbc76d867fa8c363c3803719a002d3516651674d49335955358acad0bddaf80f94b575544cdfa6189dcacbf176a80fa1961714a8226fa644de57e4bd824cdc8c40a30865366fe5bfb0aef48ffa364ec4b32b692cde71261a8b1148596bcf23c89ae5fe64c67b468ce254baaa19354b2c6fa8819e922f6976b91dd4c8f866f1da839543dfd1b9ecac387c649b88452fde1ad372c72e0f49be78d50992fe0706637cd74949bba2d2bbfc1402a8e2e465b7a79bdf656e0b31db3eb3fd594c3372b2a7f72c5517a330a9d0ee682bc92980c880ef4f82a10e08cf071be60a5f4bf5aad69631b34bb48b7c626d589ff275aa7f561b1a1624e997c3ff7adf8d92ed6ac00796f989a61b508e25182552cd5569db3359267f40f109ecae46b99af049921945dadb79deb30af107564fc95c079fbfeeb64dda0fc0d376440e9e45048a8f710f93e9af1fffb4abd0480343f355d1fcd44af63992590dd74357ee1d46b81039d5725156ecf030bbebc3ac9123e105088a5337da46ccb2f2f0089a7add6b340a8347789471816b5fb4dec56d87f95d2e03e7164636cbb195a1cc435cd19cc64926fbc11d7ae7d62421e351de799444dd15296f457c8d157f97944c729e0d58d88ff1e655d241e095ec1e0648c614b3b782afb8bbb81c253a8d6d42bff3b4225778d5465c11ea49dbab56e89034ef3e448036cb67c497ed841fd5a2ce46f17b4b440a76a683f7d6a84ece8d0a8c74d435ad14bc24ebe9d596f843fe3a9ce40768e55ccd072b675038b9794e7286c220318a21295eed6d244df1964dc1eda4708d20790fd226c584a29684fe47c12ab7f628e5aab4e50a810f8848f99d8c632fc9ce83553eba317a5b315405b780d9aac4487a301afac39b73b1ec684d2ef5cdbc530c8bf58b3db329d0cd4b832b2ef4280d9a583c7554732cfc4d3f879811478dd936d933bc7449f3128a18b93f87b10ad6c99b3a2b904defd5cd65b40e2224f476488f4d398f9707d70647fb23b8f066ecdc20a406baa021618a8ed812b7e1a5cd4c3bafb461003742303be54afa8ff9212a3515a29c16903a3b68fd65422184e5534955603eee604e5fdf89369bc4c4990a015a3b201ebc9bd11e4ed7efedaf55cb3029a3517d754a5f68ced9eff5e71f47a546d142755894e73e4d29adb37705f9ad6e1397ee17b2ac4faf07d0a6f7f06298ea245b1a02e8ec835611de104ad74a17b6374f36a11ee1888088e12774d75ab110c7f4f0d0215b04ad4d85cc6b33d99b3f9fcb809b25988c0a8895701b62991dfa9d731349a9f9ae984fc267f3a23122449c4db094b6f1252d10945a0ee3fbcbefb3824cc94afa69496acc949f124a3e99b2ab5ffcc1a4acd228c752f57d4a613729740201321cc0cdfc3bc189dfddae797e5f6642226d2e02027a234aa373c48cf512f8cb2109b4de15c83efd42d9ea5da8a4ef060062399e2007c094ad6ae7430d837393a8bb781b9d55e53683f5b057c717f36c69b3697f5b9b2b2bc275b31f0e8a030c36d95a7703e06bd4a144ef07c3f20fb0eea326d416be99e0c27162a708911c36a22e6e5c3597eb1c26893476d358238440428a8c332cfa801158e3d18504d51e9daa611b30077d290914c440bd19cdb9a3e14833b316c1f78c1aebe1aff7ee476327652065ddc519fb86d941239d24cc5daff26d38e5f38fa556c5a9b166288983ce8f8eaa30bb51750ffea6cd923de11c3d0c9c9a058720e03aeadc8f8ecb895c51e7e009a66e98671ccab634352fe39b0949b8edb2767a6f0b4226716dc31df2a31dfbff1573330c19eb1121a89288b3a8821a63975c57cedde99445ef2e79f084123d4286b11e4fb1583e01c6dc95ed9f47d165079717725a9b32ae4c19ea5eea77c05d5f35a6454dd29b3239b9a1ec3e2ef807b0b67e5df8bf659487752978ae68518ad175bb58185bdf7bcbd212f0f9933417a6c9c03d1e9caeba89bd2c820cfc99307e6f40cf291924d26fe0288b8aefb19fda4c0fa6c1b4a20f42175e929ee1b1c315746f73f5a180b012b992efe02045cbe67141755177f6d21133e960c10bc53b953c2416b95a42f67662038cf06317638f77e621e80304d277ed917e0e93242792a8babbc8b90b7bd0a43181df08418dcb3408ecd285f12f2c6f4a774c8b469647ccd16ffcc5ca4cb39764d8d5664b400b524b0d4586d4eff2a115368ab1ffbe7118f0c65cf3f85757b2b0fa9cc665e70515c6a00c8d7bfd53929d389f7dfa39f2317fbb76454904c2a178c29ab05bd3e47ed8e7031b657193de695a9ce5afd92522474198f9595fa9d64e86bed07d8368850892f011b224c965d502ee1dd299bb36842df18d124d9f8585b3eed65a5a21d4bb8c16260c1a702fa3b0a0fa4721e94ae7028132e643210bd8a56e1b93420ec01895f7d309e681afb8cec1afdf187146912eefba10af5dfef65276f1af7d68a1b95e15c38cc85846a716afba02d96a48604e4ab1f13c5751d236f15a923075728b8d29c600888bbcbdf1279c46e8c587a74ed87eb04cc74e5302beb8a52618638bb44f71c3d0fb8ae9e5fc45b6ad2cb330e47fdb695de0f5427340a7df3d2256ae96d1365d5bae0953b804c515ab0282d6c4a8dbe0880fc4058db5730d0d069f15faa8e0c1e202e7aabeca0f9ba7250687cdc0e35443781314e017c5630753d2d3c77320aca986a791fd3a7d9b629ab1ff87644790adb8f89fe9a057ca090d79db7d42dbf66cd6f4c6d63f38d0812ad427094d53c9ff71b9e55c94e97ee8e7bc880a9cebd83764fb3193acb0b916b2bad2bcb9ae511b8feb88c1c7db3794e49007f546ee8a7f913c6ea2a9e779094d2ee152fecbd0a458b0570b4d0dc7aa29d94e0f005a811c492628458a135932ccd5b7c4103c412aaa74eba40946ea44074e2253f90d93d2db8ac87311d1be82e3f167d473e31cc6bc431bb25aa3050d64eecd8b20c40556a5735c6fab50becee564527d8f65fd71fae89d751132e844d2c39d7c2cb808053b0a0325fc2485642fa273a69768dab99b8fd5f2684441ab59ff6facceec87d9bb9ff5664afdec2f07b3a087c82b967b5216d2a168eae4eb27fc79a2a1c616cdbcb19e455dc60e8832d8d5b5b5b38fc2ffd736e16de8874a4ee1c23427beb5d3cdd9b0a48b670c9685487b6e04f9c6a9ca0dad3cda39ff380689dda163a3159edbc83a84335693cafb3b99171f171f4c8966764178247dfe33ace8c0ebe549a31d5e1000d8c9290c43fb06fd7e42d9ad8712b6dce0a2d735e78ade145e37ba44705fc43dbf18bbe11f9d6a87f03b244b3a41c7b8a908155f569e659ba7c0af0234d25f60b0d152eb8df9b6f279cac41b779327d26c99b452f31389957ab1cd970b9f16745aa49df398dc46cdf9503c40591e8402d0e8328be3dfdea078eec4298e5045d988248c94a648cd7658a3b19a78abff7ef181091711b25c5204865e371855ddf1aad8150e4e943fb0743da887f8d4f1fce4c4847b1c57cfefb43f9291e00ba349c13cae3c9f376b1b06259256d44966408535696a3849c1cabf280847545e09978731b26750d61651f3fc604207384449bb73af6566366383207db2cf7ce6ef83d1f35098bc8f8ffdd42bad954d53f22374651db3dedf9221876a4abfd46d1ccd262459b2a75328f809164391d39212bcfc42f4b900622f24c0e822af67f0273b1945a2b53d638d2495ada095c2dcb7cf1e1efec68ed1f50d2f29d624be23eea1eb78c723dea8c60cdef64a9459087a237bd7bc374631665b45a770c033b28bfbdddc829f3c96fae7a14e68b7d2d737d047e873fbd22c90830f86fc944d58fa2e11deb414fd666d959665b3a3511f5636a2679592ae88f480d70db7741d539783caf28245c2fca5c0cf6b4e42ac6f994fbfcb296e88778f576e0e108ab0629de686113a6e6d5ca60825b837030bd2a0fcb00b77e3a192b5cd86b0a0da82317ffbae44d16a895087ab5750f4de31d669cd3d15bb9f50ad0904c4247c77fc14cdb7b411dc74d8c2250b0ba595c5dd7b488d4e95cede5a386b469f7c50105faafe3cbc36f9f89d9260768dd18411e28e4fc5c17a58bb4d66ae0c34a1cf5a8511fbfc4f32ec63d9245b3e452e946ef6c2b585bdee0de7381b738265dcb4342587dda5fc32456d35970ec09b312ddab1ea84cf728c1fed0ef6df2e956d3eb4b192b06482eae3a604b6b5d58ea588e877f2f30234dbd23456b161da796a7f628e1e83b20a390003d4ceedfce0f11ef0d3e75c4505a7730104997c770b2cae69499a7829af605cdbeadaad73bf8d5dfd11e7adea4ddedb9b12209ddeaf0c07db5664b7f95824d1687576dc7e2e217cbf71dadcfb3cf6bb78595c3447f3f421758464e0fa3f6b997a115b4d0d6d232fd1076bb830ff906a44e314291553a2a28d24414316ab1e1f0a5348970c67f72fa422e93d2f866dfe4a99e0aee8ada7fa869a6c7c6901208ab5e75fafe3f4eb38fa7fd76707e29c6f8c26a82c661feb380dfce7ad40e0063e3a74002d4e21e586b45f78cf6b4df50fdaa3a92ee3830765edde30f94f3f38730b5c33cecbccf604ecc17da053668431cd6aa0a3ce678dad9e81e94510e5a9ff9310879993656c2cdff71e30d658a4aa63ea8a0b1ac7dc9e10a03057b1d5c43b0f1ca206a9976178fd6be56b022346e7aa4154417f4a9bfcf42a7f4ddcacee01171ec682087ce26279d5504a17f9c2e322fd2f008095f17308d0ec6358b8926504b33d775c913e0e18df8a20ed75b0a28ac86111e07c2c05ed4bb197471948153cbec11004590b5187456a5364f37c14e4d461c9afe39e455be909387a5f8ad46ef84bed69b70eea0822fcbd21216f8e17c8fc7210f8493f64d5cfdcb59b4a3195cc842afbd2e8f530f21d1e151326d062bd4dde48b5a76e4ce87dd9be4d4594e70def06c8b666282745a79a0fac9e725bfc4fe63c39e96522f706a28e71394194ebf900332ace45095530ae4784bb454613b8612e89ad09d53d0107eaa970a4907b8758e830141e0e98986b34977a3b4de153ef0a78db7b8a1b8dcae56ac26c8b94c6f86ba830effbc83ea473f3af75547d246658616170730f017776db2aa3df8be988b3939722f62a09cfc1d142c845a2014d12ed01787886e03bbfa6945f079498ee7191cd97df9136aba058029612fabf11b3e8e85501c8f102641a0b519c92c3b21be288800d63eac770630fdfc83fb42c7848a0c8616d35b2a7c6e0a9f2bc82461451077cedfcc279c01288e920b71f7fdfd75ce89acf0a70548c3bc4545f9754461250fc4c37cbdd9eb2682154dc240c5529c01e5b9fadb096e11e7bbf2ddeb78eeeb525ac7c811cc7e328a7ab080f4bb104b25e6837cf85496cd35cd25b1aa5e2c9c724d1c0fa9ac6eb0983fe1590ee21d67708f1555ba90f76e4bd2b98fca0c9fb522fcca1095e01765486d3a3127ebf8dcaeab7564990a5a395d192dc2cb1e9379fdfd0250b65e21d6a29e353822b9d0d5de86ee5b352cf9fade56791311ced195666eac8320586ddb0b486f6d73b5867e7e97e3b568200e613cc5d195648f984da025b2e931f5c6f5651dbd32a4c2ac439c1039cff2aeb1b805ab1af5a7ae40bea260fc51c9a23234fb65049762a8a32639196a19cb87bded0704c61a12e5a4ba8e2112e4708ffc064474b88920def7ec9fa1df0695040c442ebb2e31a601136f374e2f988da06ea884836d2aef3d5afe40f8c377dac56afa25e8b3bb6862008db6bd5374bc355caffe27e57a65164fd7ac3896c81c8ceecf497c791ba5c83cd70ebb34ec5bbf3f57871fb9cf193f476fe068724177416fe472594c60b6e6d91709f1eb0283b1a1523695d194e29fd49fcb59761b78c595ef0b37d701a18bea134a0c46db9236879767eab228d034664913b0afdc42e7089fb415bc063b8a3214a5407250e5a0fcd658441d272f5a56f9d35838af078b3bce48a527fd78c4e0e42470576e46c92c407d646a04eae88c6704e519f85f37f630c1356d5dfcfab04caeb5ac8f7e71d9993491eef606c5beb0432c43e05d8c0d1a23dbd0cf90d0c6df6b7c3bc4da1c5934070b349129caa999cb0f50558aa719b3f3d355577301c5571b9214cd4aa90be78663c2416f6883e3f2b857162c1b44e14ad6ad41c1479777328103387f0a215e2a7fa4371cdeec619e7008ab246048d232ca47515449ffd3395b59506e25c554cbc9310f624dd14205ac5cf6ec623f5da29f86aa286ccecfde749837926f1095e06a232a2ee9587fef0a218d77832eafde74198d2952ff817be36eb58a4657f3d3c8e9ec84e6d30e64207600287d8ff3418859a2ffc9600c3664690fe55b8a5e428bed2782ef83d6d4b663e57db6a4c8a7de9778197c5a0c9045d93f9862c8643dc36a2de601fc038a7bd843de556dacb4f4392e855c54b90c547121930559603b4cbfc041839e4d240f57a148f615c739df1ea6d8e19fd8b9efc9a02edd0cb90247692f097dc18d677ac6bc723a2e72831e19628d8ae4389a084b4c640f123ca9ce06cc746c4f539f62f36acd7ea4451e971ebe82f9bcacdaebcf2587cb2c7d423c54782e54a8b916205c49c2938d8bd69fbc425a2779afdbb7339b2bb954d866e9d05b89097b722eaccb57cf393f52a357262c7d1082f9ecda3d22de36c5e68ab061b6ba12bbc91f2795dc49f0ce5ebee1cb2f3c5b2c108c114679004673f29082260a838ca300779a0deb1a6b59d55d7e5a954e3cf7418ab209dc25daccc1a8c55210b5c33250f9391d51693f7be51b3695f871d823c34eea685e6329592e95e37242cf92962b17412ab82030fcd66290d063ee93107666ae6225b3bf4510ff7db5410d6d25e4e4563093a7063f64495497582628ea9b9407c0d164d77966fa99fd2fbe0451a966cc2aab4c971047810be3417e3d4d8d1845b349a3fe628963ecd5ea204be4c97f571618813ce660b35a441f372f0c11a48c8e1fa6785633586c2b1aff83b1a501d920246f865caa7c1a83611706d004256bdc4f6281166534e2b6c48cca4f4d2a0397e19e99a9822c66ed162d05674891a710bde92b9378b513914201e9fc55a145cfd3538dd3bbde4f7b95b1a604793e99051157ea896af05336d8ad638e81e0cac11431780028157d60db1a1cb05d1731dbded4007e8d3dbb67e1e6317408e4a6449e6c976adb12e710429cba2e83ec850f19cfc7a88fff2089ab80a29157fa5bdd82dc6f9cd698e4d7f4afe9b44cffd9eac1602a158445fe0aa5f7fe91d532fbbe05fa049f8bdc4cec033e82ec31da2b28ccb426cb2c7b7db0e40d8dc064933bd44827538b1106733e3da33c292aefce03acff1de566bcbf6fe705fddaa400147c943e5ef2f11d470f345056906d049083828c0120cf990d3d5ee3abecd72204ec4426b3fea1ac96e38f460daebc48f4148ed8f7ce555245da8c31732a73af8269a42384b0b457e68feedad229761e05cc58cfb96d184ce16c29cf7d6ce8759dec6234b2132b13b80e542fb7271bfefe1dd5a26e88051a80a29a2624105bd478b6b04f7c7c995e4da9f59b685e64cf03b2cdcad56a1786a4834f1ba8ebce31cc1a23cfca84934cf49b92e4124a2f0aecf07f671be55a4ceb2dcedd8cfa123acc1500ec85c4be58c8128dfaa1dacfd727774e06598be559af1c2caa64b7cb95aaaf8db23589598f417e7db0c67899d570d8c51f4d3c730c4fbd09c231daaeed08ce7dc5d34c88ce1aadb1d0d93a514a64d7d2fbc690cf01ef579378e7e905dbbac7e391a3c3534f145dbdecc5ff87590b874e3d1d20d5ff135de4ea0d9baf1f10e254e5f0d0c444584dcbcdfd898fbd9cf9df0ec73736408cc6acad2e6e8910347b2b57c42277519f63a18a248894829d8908f87fc915cd291f80b0b845f38f653ce9bce7275dd30a66ef359369d87405394b904649129a04d1fe8cfe23c571d3202d8f8133240fb7028dd858e4ffebc7a9167569f7870a25447f591c6ebfb302dd0348962e0a1aacafc57f6dcfbfb57e485074212d4242720c8d4edcccc2aafa576be55661fa96017ebafc66146d9834160ae80a6043265b3296648e9a3ca20d04a145cb84fdff083b910d6d7ea5c94ec6359e1faeebafb54bb05df108dfc8043ed1351e23701de133b1cceba0175cb67b71d98887e20222cca50221efe8e6bd4c902be2ffe976d284fc56df997e3eec98bb7a2fdf14fde8650cafaf709e5898525cf928329c4f9797f69d60c199abf22763bf6f8c5235fcad3d90ec10d2eb450a8e276d3c7c4c7da50f41abbf1113f6d8793ff1b525e83fd8d54c5593f0c746b14dce942b47532abe43de1a0e5e06af58ad24aa34a187d0f6b8014b87da783d1fd7ef310321fe11c8ea2978d70e8234ae3212e882cf213161c1091535da19ee66967f0f90f9a756d13ce0fd5e0b173861e1e12fa4f2354a023a2dfb40a3507ae6badb0d0be99bdede285144679a9ee6b5fcba31e086f367a836510482f9feb9c274fe6812d075b7051960feba323b28994d6da3c80df1d8a294f00feeea122cd1d6bec52c30a8967911da0a42e3e15a4bb3e3e8b82856fe286373cdc729492824932f19759e66b6dbd6ef336b3722c48063a98ebe8db78732206b03d13de77330978ee486680bf9fcc7ec4d609eaf07ea8f0820b3b75435e4e314057c1addbbadf3d5853d7ad77d0b5a8e0b17dcb550182e3ee09d08a0b2b908a310419f5238140151e17c8fb21aa9150f100351b8b03bc8fcbb9b32e4c2ab1b96a955fd78594027b11a5016cf90a15c810497c8fb708020ed312c430b97c8eff7c581c9eda5ccbddf4f00526286c2ceeeff0ae25f566b4ac8ab1eae05f58378ae27eadcc73f13081de21c8342137bc6d2890e78e4fa330bc6c4e6f68aafe9c93d4f7dbf659b34eb491625cd0280b9c30d5819aca42dce82237c1ee6d1639a1bef94f633150039e62397680f0736df977608d09ae93353a6174e9b9c6c36c86ade26075b9e3fadbc30d82e3d971549d6cb3dc683b845571dba995bf3eed54923f661bf023d797afd7900f044b7da28e9010b9df5ec0f1cc46ea2787db74add38374a5e62742f9d8d95c70b8f51b74231c7b5c060a9a92bdf0f7a9926bcc52ac6a07d551fade0c4b7970d0e76a0ac6c559ea66329e2ecd9b16afc826bcfaa9c852b58b851d1a78de66917ae45d7aa01318c47be0695de008f42dffbdb733caf986fd3c6ce4d05878f49e4d7d89af06e149c827464b17759bf495bf47ae86dabc2bb6bc4b889310ae6fa0b4a7f53563f89ee2eee4bd765792ace4bf15ec073738eb43f9aecb3aeff40b4a9085f50ae1488a39b4ddef03582eb24706097c4b2e29c696355aa5652a6db9d2e016c9a13c21a35dadde3be964d770387591e689118989b8d129acf4fcdc8cd21d7381702ef292794b4c53677ee1f4bd8882061b74ad45ee93d0b7485bd049920b3c692c35663f011428938e34e391781aba508d9c1727ba5dc67c5138c1d6d5fafd9455aeb4df525c091479b2acaacd5281a628daa7290ebc2d2c6a144582b033bc17073c6b02f9a459752f83a1f00a3faf350eb4f81b1e1ad2b436f155e46fbea35bef47616074a734286e41ac6d24c1324ca14737f92b5bb18f61ba3d8d1b0cc9c24d88964955a44f9f965950bf7d33c5a430cbf7f529a09aae06422297404a4c2a59c4b22a89777453f820a5833ef659d57e1ec0986f79b79178aa805f21d5393a9996d3bdb00be16f870a26230246b628db5bab833bbe95c2e0b3045177460c9c15b4be81b9a99af162676e3e4551115585bfbae3522c8b3f9f34fe44500c030e60edd12b412e23373e3c4b17042d965d7b71e8c6b93af1779694630e748e13b52834242ed792226411899abcd40b0e083840f51e99915aaffc65296e5b3e52507babfb43bb3cc9cc0685b49fd1c3e80d15716dff08ba10c861a5f70fe283402bec7170f0e53c59a8f914a01db284d06bc345b90993ed246b267d71a6b015eb9c04fd6db09bcb957a8dbad96b6ec75a5b5a5f72556958e43dcac969655db71fd0503b32ee712e621b9c9811891ed41d824e903689ef44d7caa29ea37ac38a8f3779af6b79c038ccc59243745fc8ad7c8f6c1e36606ab492b76ac1a0ee297e2d675ca07e6152ac8eab8316e9292f5934dd4d4392e0ea95f46e9e14d1e82f9aa5af79a3745d9c8639ef5d970f38c90d3d678c7bd7d1cfb615b17bcf276334b44564476f20a607daa248d173b740cab5f9e31699e6930fa20e512b3fa959ee43d8b598a273fbfc1ca7ca4e81faddfdf240cceec9bcdc13b99d602f8c85f0b8902721b38861b48530277a825005c4de394b7fa50fb0bd6a51eacaf933ca66dc88b6faea501c52f670ba53d2bd26c6b5b56e5d330cdfc9a34911f630d1718a03a65bffc8b906509ed46be25309ccc23be82b0fea3ab3ddba847650422d97803dde123456d9076d429fdb8f0923c30f9ee57bc18848a8f5b4702974d129ba8da1fb70eac4fc0b493da4304c6a6226c46401eda29d33f6b2026193fdb32c3b11b80142210973c740a0e5c5083c2f9d9ea4149cb906e8dfe861103c9f7a8c9f31185715398c8342c6339c81da21b819656bf7c6ac882eab97520056124d7d9b058cd527dc6cd09aaa40dd9a6d1000fb03c84e6110945b10b15dfef3c6c39d49dcc4130b17966867e9ebfae342dca23e44dde79ecde37ae763bcc5a90c59a511b6ea6ce45ec4d518f0629d48748bcb9e205f2506174e7ddd9a8ba9b9da5ae24b7a5f513e1816235af200ca9e2378bee0b4f21d66a8e06f1c2b070fb32431a0046e68ba0924128302e4b00e47981f90cd2f6377a92ea8b7669291dc04a546a24a0b71c6dd171a149a2188bada45c597905014ad81713caf4eb89b4ddd41184dcc2c296c3e673c1f473db8897a353f4ff2636cd33060ddf405c766abaa432c669685db821f03766d1bf154f7d228a12783da4a4041f554a989a7fef73bb1b9544b840ee384cdc19f0643c702e5b453dcb6237b1adb7c004414371debe0aba662e2ada2beddce27cc2af38920001747d88ff8507544b3439c2a18851fc3ac268364b9d6b496df20eb6d93d52bf5ff3e7ef337895e70853c598133f7bee52a5e62b88867249283ec741d3a0cd91a36f9decc9dd73ef38a84616d037130e5b4b7a8fcd567f890c0a5ba1aada20e04dc5890b7962572e6e2fe9b18333251a7b7e8969858086d3a1a7085b730b08e78d2f61ea4d439bad13007b4edfce1907e1a8f11a72efadaaa6820267bcf8b9e8a864d161680ec8b9efedce71942a763933f2efba34b04dfe5c4190c454096583e921ed167df76c82444a56e6a8dc0dac2a618a221a3f745a09ecf560e3a60e7b0be174e140228c2ae9ffa0f8ad3841db7f1f5e04c74de050c4828a7fa8bada855c5a118fefcc047e56e6f866cb0cd6c6eecffeef9cb3897c4bbff1ac5a2ff395ff57795b545d09f01ad32fffa793ef2f7003c88cacbe6c056bd1ba356c3c91de6061fcea1ea95456a2818b5e05b4a4b266ed48d4c8437f0128ae85d4a5ef52342c0304f9a321e9ff5ee848110f119de74ea7aad7afb60e499f2c4de90964d2a6709280d6f7d70455f3030ec5941df85be4c5e7a81cc88886450e59d7930c366408aa15ccc89c67959fb78e3fe7b3d7b31e809d8b523b50d82ac5e884f76ec7f78bd3fd0f110bd47dbc91e28066aa27a98ce3c1bac62269266a8b81cb5e4281d206c27379bc1fbd47ef74f083f50427e7a236ec27fa9fa470fac86df1c32665337fdc93f0a37189885a06a444bd6b19e7c55643c3d52a81ede59518ad7c3d2dc91d5a672f2be87ac8da668900136f6c2fc20817b14a57587679b7fd0c31753ffbc36896eb1918595232ad9d577c0189392c04929c50a4f502e45e3ac809484a95327ec13bff1c96850e94cc5c7bc4fff67b080482ef030c16582351c4992a0c957943f69b8ffb44dd21642e54c5823e0401382196ef79e961ea7aeee382b9d5f9d79a59621253e3cb8c2401f188021cacee1bce7d97966cd1aed14b059710302dd1ec450edaf624b4bfd0be639e3c45e607c44c696184d3f0498dbd8fc2f813395ea6510d651b67599d2602fd981de19acf0362cb51053e53698d7d1a891961b7337004a96dfbfde1d717538bee163387fba15e4f5371673618bf623ff23f4f6b1c5b2daebefbb4017b2fbedae5f205e031ed143e358baf386a51c5d58cbccd044f2c445769d834f713da6679c43960f500ef44878e14ed7301f0bd272b0928c85f6d0bced1a6e09a2cce912950c435f5a1cd43005b51a74c64553dcb51156409136

SMALL_LIMIT_SQ = 50000 * 50000


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            start = i * i
            flags[start::i] = b"\x00" * ((limit - start) // i + 1)
    return [i for i in range(limit + 1) if flags[i]]


PRIMES_2000 = sieve(2000)

# Pollard p-1 exponent: product over primes p <= 200 of the largest
# prime power p**e <= 200 (i.e. lcm(1..200)).
P_MINUS_1_EXP = 1
for _p in PRIMES_2000:
    if _p > 200:
        break
    _q = _p
    while _q * _p <= 200:
        _q *= _p
    P_MINUS_1_EXP *= _q


def jacobi(a, n):
    # Jacobi symbol (a / n) for odd positive n.
    a %= n
    result = 1
    while a:
        while not a & 1:
            a >>= 1
            if n & 7 in (3, 5):
                result = -result
        a, n = n, a
        if a & 3 == 3 and n & 3 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _mr_passes(n, bases):
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    nm1 = n - 1
    for a in bases:
        if a >= n:
            a %= n
            if a == 0:
                continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def _strong_lucas(n):
    # Strong Lucas probable-prime test with Q = 1, D = P*P - 4 chosen
    # so Jacobi(D, n) = -1. Returns True if n passes (or if the P
    # search is exhausted, signalling the caller to fall back).
    P = 3
    while P <= 100:
        D = P * P - 4
        g = gcd(n, D)
        if 1 < g < n:
            return False
        if g == 1 and jacobi(D, n) == -1:
            break
        P += 1
    else:
        return None
    # n + 1 = d * 2**r with d odd.
    d = n + 1
    r = (d & -d).bit_length() - 1
    d >>= r
    # Binary V-ladder: track (V_k, V_{k+1}) for Q = 1, using
    # V_{2k} = V_k^2 - 2, V_{2k+1} = V_k * V_{k+1} - P,
    # V_{2k+2} = V_{k+1}^2 - 2 (all modulo n).
    vk = P % n
    vk1 = (P * P - 2) % n
    for bit in bin(d)[3:]:
        if bit == "0":
            vk, vk1 = (vk * vk - 2) % n, (vk * vk1 - P) % n
        else:
            vk, vk1 = (vk * vk1 - P) % n, (vk1 * vk1 - 2) % n
    v = vk
    if v == 2 or v == n - 2 or v == 0:
        return True
    for _ in range(r - 1):
        v = (v * v - 2) % n
        if v == 0:
            return True
    return False


def is_prime(n):
    # Deterministic for every n this program can meet (< 2**62).
    # Caller guarantees n is odd and > 1.
    if n < 2152302898747:
        if n < 3215031751:
            if n < 9080191:
                bases = (31, 73) if n >= 1373653 else ((2, 3) if n >= 2047 else (2,))
            elif n < 25326001:
                bases = (2, 3, 5)
            else:
                bases = (2, 3, 5, 7)
        elif n < 4759123141:
            bases = (2, 7, 61)
        else:
            bases = (2, 3, 5, 7, 11)
        return _mr_passes(n, bases)
    if not _mr_passes(n, (2, 325)):
        return False
    verdict = _strong_lucas(n)
    if verdict is None:
        return _mr_passes(n, (9375, 28178, 450775, 9780504, 1795265022))
    return verdict


_prime_cache = {}


def is_prime_cached(n):
    try:
        return _prime_cache[n]
    except KeyError:
        verdict = is_prime(n)
        _prime_cache[n] = verdict
        return verdict


def rho_plain(n, c):
    # Brent cycle search, gcd batched every 128 steps.
    while True:
        y = 2
        r = 1
        g = 1
        q = 1
        x = ys = 2
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                yy, xx, cc, nn = y, x, c, n
                for _ in range(lim):
                    yy = (yy * yy + cc) % nn
                    q = q * (xx - yy) % nn
                y = yy
                g = gcd(q, n)
                k += 128
            r <<= 1
            if r > 1 << 22:
                break
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def packed_split(ns):
    # Pollard-Brent run simultaneously on the product of the group moduli.
    # The packed state reduced modulo a divisor of the product is exactly
    # the state for the remaining components, so solved components can be
    # dropped and the product shrunk mid-run. Returns {index: factor}.
    idx = list(range(len(ns)))
    res = {}
    c = 1
    while idx:
        big = 1
        for i in idx:
            big *= ns[i]
        y = 2 % big
        r = 1
        solved_any = False
        while idx and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % big
            k = 0
            while k < r and idx:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                q = 1
                yy, xx, cc, bb = y, x, c, big
                for _ in range(lim):
                    yy = (yy * yy + cc) % bb
                    q = q * (xx - yy) % bb
                y = yy
                g = gcd(q, big)
                if g > 1:
                    remaining = []
                    for i in idx:
                        d = gcd(q, ns[i])
                        if d == 1:
                            remaining.append(i)
                        elif d < ns[i]:
                            res[i] = d
                            solved_any = True
                        else:
                            yy = ys % ns[i]
                            xx = x % ns[i]
                            found = 0
                            for _ in range(lim + 1):
                                yy = (yy * yy + c) % ns[i]
                                dd = gcd(xx - yy, ns[i])
                                if 1 < dd < ns[i]:
                                    found = dd
                                    break
                            if found:
                                res[i] = found
                                solved_any = True
                            else:
                                remaining.append(i)
                    if len(remaining) == len(idx):
                        # Degenerate polynomial for every remaining
                        # component: restart the group with a new c.
                        idx = remaining
                        k = r
                        r = 1 << 22
                        break
                    idx = remaining
                    if not idx:
                        break
                    big = 1
                    for i in idx:
                        big *= ns[i]
                    y %= big
                    x %= big
                k += 128
            r <<= 1
        if not idx:
            break
        if not solved_any:
            # Fall back to plain rho for whatever is left.
            for i in idx:
                res[i] = rho_plain(ns[i], c + 1)
            break
        c += 1
    return res


def batch_gcds(remainders):
    # gcd(n_i, PRIMORIAL) for every remainder, via a remainder tree:
    # build the product tree of the remainders, reduce PRIMORIAL
    # modulo the root, then push remainders down to the leaves.
    levels = [remainders]
    while len(levels[-1]) > 1:
        level = levels[-1]
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(level[i] * level[i + 1])
        if len(level) % 2:
            nxt.append(level[-1])
        levels.append(nxt)
    rems = [PRIMORIAL % levels[-1][0]]
    for depth in range(len(levels) - 1, 0, -1):
        level = levels[depth - 1]
        child_rems = []
        for i, parent_rem in enumerate(rems):
            child_rems.append(parent_rem % level[2 * i])
            if 2 * i + 1 < len(level):
                child_rems.append(parent_rem % level[2 * i + 1])
        rems = child_rems
    return [gcd(n, rem) for n, rem in zip(remainders, rems)]


def distinct_prime_factors(g):
    # g is squarefree (it divides the primorial) and every prime
    # factor of g is <= 50000. Return its distinct prime factors.
    out = []
    for p in PRIMES_2000:
        if p * p > g:
            break
        if g % p == 0:
            out.append(p)
            g //= p
            if g == 1:
                return out
    if g == 1:
        return out
    # Remaining factors all lie in (2000, 50000]; split with the
    # adaptive primality test plus plain rho.
    stack = [g]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime_cached(m):
            out.append(m)
        else:
            d = rho_plain(m, 1)
            stack.append(d)
            stack.append(m // d)
    return out


def fermat_probe(m):
    # A few Fermat steps: catches semiprimes with close factors.
    a = isqrt(m) + 1
    d = a * a - m
    step = 2 * a + 1
    _isqrt = isqrt
    for _ in range(8):
        s = _isqrt(d)
        if s * s == d and 1 < a - s:
            return a - s
        d += step
        step += 2
        a += 1
    return 0


def factor_all(nums):
    factors = [[] for _ in nums]
    owners = []
    remainders = []
    for owner, n in enumerate(nums):
        if n == 1:
            continue
        tz = (n & -n).bit_length() - 1
        if tz:
            factors[owner].extend([2] * tz)
            n >>= tz
        if n > 1:
            owners.append(owner)
            remainders.append(n)
    work = []
    if remainders:
        for owner, n, g in zip(owners, remainders, batch_gcds(remainders)):
            if g > 1:
                for p in distinct_prime_factors(g):
                    q, rem = divmod(n, p)
                    while rem == 0:
                        factors[owner].append(p)
                        n = q
                        q, rem = divmod(n, p)
            if n > 1:
                # Invariant: n has no prime factor <= 50000, and
                # neither does any subfactor produced below.
                work.append((owner, n))
    while work:
        composites = []
        nxt = []
        for owner, m in work:
            if m == 1:
                continue
            s = isqrt(m)
            if s * s == m:
                nxt.append((owner, s))
                nxt.append((owner, s))
            elif m <= SMALL_LIMIT_SQ or is_prime_cached(m):
                # m <= 50000**2 with no factor <= 50000 must be prime.
                factors[owner].append(m)
            else:
                composites.append((owner, m))
        if composites:
            rest = []
            for owner, m in composites:
                d = fermat_probe(m)
                if d:
                    nxt.append((owner, d))
                    nxt.append((owner, m // d))
                else:
                    rest.append((owner, m))
            rest.sort(key=lambda t: -t[1].bit_length())
            for start in range(0, len(rest), 6):
                group = rest[start:start + 6]
                ns = [m for _, m in group]
                # One Pollard p-1 stage for the whole group product.
                prod = 1
                for m in ns:
                    prod *= m
                hit = gcd(pow(2, P_MINUS_1_EXP, prod) - 1, prod)
                pending = []
                if hit > 1:
                    for j, (owner, m) in enumerate(group):
                        d = gcd(hit, m)
                        if 1 < d < m:
                            nxt.append((owner, d))
                            nxt.append((owner, m // d))
                        else:
                            pending.append(j)
                else:
                    pending = list(range(len(group)))
                if pending:
                    sub = [ns[j] for j in pending]
                    if len(sub) == 1:
                        splits = {0: rho_plain(sub[0], 1)}
                    else:
                        splits = packed_split(sub)
                    for pos, j in enumerate(pending):
                        owner, m = group[j]
                        d = splits[pos]
                        nxt.append((owner, d))
                        nxt.append((owner, m // d))
        work = nxt
    lines = []
    for fac in factors:
        fac.sort()
        lines.append(" ".join(map(str, fac)))
    return lines


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    count = nums[0] if nums else 0
    nums = nums[1:1 + count]
    # Deduplicate identical inputs, keeping order.
    seen = {}
    uniq = []
    for n in nums:
        if n not in seen:
            seen[n] = len(uniq)
            uniq.append(n)
    uniq_lines = factor_all(uniq)
    out = chr(10).join(uniq_lines[seen[n]] for n in nums)
    if out:
        out += chr(10)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(out)


main()
