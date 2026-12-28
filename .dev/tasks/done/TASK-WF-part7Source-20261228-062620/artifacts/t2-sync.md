argv: bash -c 'cd /tmp/sc-1774-p7-sync.eUb0Ix && make sync-dev >/dev/null && make verify-sync && make lint'
exit code: 2
result: fail
complete: yes
summary: kind=command kept=553 of=56790 truncated=yes
raw: .dev/evidence/TASK-WF-part7Source-20261228-062620/t2-sync-20261228T181100Z-6d4e5784.log sha256=6d4e578446fe1817575fa89797ec7704112fbd378172b7270e11c9d6a0d7f83d bytes=1916516 lines=56790 redactions=0
@@ raw 6-6 sha256=45f7a90c2f0f67e501ea261028a0e766d6a5f646448f996d4f5d390538120266
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
@@ raw 454-454 sha256=fc84cc28ec79018030c0576d31cb3c1e905436e8aa0ee30643e26e86e16410a0
  Errors:   0
@@ raw 504-504 sha256=1f41b3518041b090e2100b0c830a8934544ec70b2fde4e535647fe659c0d1aa1
 7 | | from .code import filter_traceback
@@ raw 507-508 sha256=07040c955924ec3fa554eff759cd62b562802b54fc831be51797d1c03fd07417
10 | | from .code import Traceback
11 | | from .code import TracebackEntry
@@ raw 517-517 sha256=3e77a00bca7dcb86b3dcf643e6ee9a19bf49879c7a50f05c7f76820bc07e714d
   - from .code import filter_traceback
@@ raw 520-521 sha256=737c98db0dbbc0c6d3475ec9a78c40d9f4e2eabfab87c9f80e72eaaf4f4e74eb
   - from .code import Traceback
   - from .code import TracebackEntry
@@ raw 529-531 sha256=dbac72abb4123dfdcd0b43ce7f0294f69b7f743dc67c9ca696d5d31f1bcf122a
9  +     Traceback,
10 +     TracebackEntry,
11 +     filter_traceback,
@@ raw 556-561 sha256=b9dd5aa0702057d73fbfe93432176c71a1ea13ef73517731f14999ad484a16f4
16 | | from traceback import extract_tb
17 | | from traceback import format_exception
18 | | from traceback import format_exception_only
19 | | from traceback import FrameSummary
20 | | from traceback import StackSummary
21 | | from traceback import TracebackException
@@ raw 564-564 sha256=45349d69891607df1103ee68eabd7b2e5d0edc0d6ebbee1b7356f633fbe25479
24 | | from types import TracebackType
@@ raw 605-610 sha256=877845860c462f1e5d3a3b506d09cb91e7e83be55fed8ed9866700ad941db252
   - from traceback import extract_tb
   - from traceback import format_exception
   - from traceback import format_exception_only
   - from traceback import FrameSummary
   - from traceback import StackSummary
   - from traceback import TracebackException
@@ raw 613-613 sha256=c13f6092efe7a8323c4c32fca74ccf7c6e8b45b8d02832496f28e06d2bb7ea84
   - from types import TracebackType
@@ raw 627-627 sha256=54dd337b1009978f440765b1de449a6a9fa0515b8714aa5223ea5c5be0b85430
13 + from traceback import (
@@ raw 630-630 sha256=e9f3e6d702c7dd7e3e7273b97fa91d329249c63e258bf0d60f1be0961af2dcc1
16 +     TracebackException,
@@ raw 635-635 sha256=fd72396d230e2f9571e29d15394e6979cf281a0a7826dfae292a5bdf8dda8c3d
21 + from types import CodeType, FrameType, TracebackType
@@ raw 670-670 sha256=e66a3831364644de8fb292d1193121391e8a6d3cd36c031aa8dbcc7a42e573e3
N806 Variable `HTTPError` in function should be lowercase
@@ raw 675-675 sha256=1a94890fc65c070a1e734785fda288998f09d327eff5fc0ce6e7dfe313e00e46
477 |         HTTPError = getattr(sys.modules.get("urllib.error", None), "HTTPError", ())
@@ raw 677-677 sha256=25193575c95bb10b808b6bdbf049eca1d9e13b3d3f26ae2f32b589a05f0f0700
478 |         if sys.version_info < (3, 12) and isinstance(exc, HTTPError):
@@ raw 882-882 sha256=06016b44af15440ec47b6036853ab05589512cdd70f62c95ed9467c36ea47c77
  --> .venv/lib/python3.12/site-packages/_pytest/_py/error.py:3:1
@@ raw 945-945 sha256=767cd7d3be79e3ff67f836f5dbfcbc6a02faa71dde37b9314f3b2732999ddc4e
34 | | from . import error
@@ raw 982-982 sha256=816541756a48585e214ca811ca6222f25cceca2723b86807eb47cf9c2425b3ea
21 | from . import error
@@ raw 1091-1091 sha256=d516242519271239e40e4f3a33c7a53e2fc2186d86906d8e1992be4675b90e98
 2 |   """Support for presenting detailed information in failing assertions."""
@@ raw 1398-1398 sha256=b2e4bfe08e8bf601ce13cc11376be17ba395857bd29d9f2dda79635fad17e32e
 1 |   """Rewrite assertion AST to produce nice error messages."""
@@ raw 1665-1665 sha256=bf7a7625abc35618176e0185533ad456f841b5139e6fc2f00dc68a2a8a34a0be
17 | | from types import TracebackType
@@ raw 1692-1692 sha256=33642bccc5678affefa43cd17f3e1bbd1c270a32211c63a3382e567026a822f0
15 | from types import TracebackType
@@ raw 1806-1806 sha256=745eabee3963b216dc51a36d19935509bc60be2429f7065ca94935ae2e87e04d
N806 Variable `ERROR` in function should be lowercase
@@ raw 1811-1811 sha256=d8b4ff1a354f9eebc52520fd57aa93f10b82dd3ce24eb9f31ee5eb0e1b1c07ec
278 |         ERROR = -1
@@ raw 1814-1814 sha256=22cd9e3a8d1523b0142e0eab016d43d50932d295dd79e9064757ef5c5d3beac3
280 |         return uid if uid != ERROR else None
@@ raw 1871-1871 sha256=b65485b142737266fd180f2f2e3b31969f1ecf4d130c5bbc55a806d52d93156d
53 | | from .exceptions import UsageError as UsageError
@@ raw 1879-1880 sha256=b245bf7cfc55d8330d0970521e4e6aaa23ff9cbc2d03a052e01f6767b5b98c0d
61 | | from _pytest._code import filter_traceback
62 | | from _pytest._code.code import TracebackStyle
@@ raw 1893-1893 sha256=b09ab7e723de65f56d3eebfcf0aa6a71d76be095004c1718c8c8012435595d68
75 | | from _pytest.outcomes import fail
@@ raw 1974-1974 sha256=66081b5f92c1e3af27b27aa0f9945919971a2ff5cacea5801d9f3ae58e289320
   - from .exceptions import UsageError as UsageError
@@ raw 1985-1987 sha256=379ddfd8ba43feec60af5b0c59b5ddf42b6fdc3b69bbcf056f144d95c6d44788
   - from _pytest._code import filter_traceback
62 + from _pytest._code import ExceptionInfo, filter_traceback
63 | from _pytest._code.code import TracebackStyle
@@ raw 2008-2008 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 2016-2016 sha256=2591e2ade259b7e6abb0726b593b5a9ef920849be1925d19714b454231b1b77a
74 + from _pytest.outcomes import Skipped, fail
@@ raw 2031-2031 sha256=c339ac4c482174174076989023b4ace7b2e88ffaeff0cbbce99306fda41efe32
87 + from .exceptions import UsageError as UsageError
@@ raw 2108-2108 sha256=2f78f58cc0d1bd41101bd24ab91117ab367a9dba4114ef6869bea6c7e7b0062c
23 | | from .exceptions import UsageError
@@ raw 2143-2143 sha256=07f35de6fef2773d9f7f979d20040c00fe5b9907973db60594a884a4930e692c
   - from .exceptions import UsageError
@@ raw 2148-2148 sha256=bace9be5acd42bd66b233cdc0f4c169ed8bc3692c2456c0030b2eed23f02de38
28 + from .exceptions import UsageError
@@ raw 2170-2170 sha256=1840f538c3d9b6e8e1db63fda78adc5d7125b07c7505660c0b1a03223f748d26
16 | | from .exceptions import UsageError
@@ raw 2172-2172 sha256=41c32e39cf6d70448edb41540278600561946c1d03e711f92844042d183ab34c
18 | | from _pytest.outcomes import fail
@@ raw 2197-2197 sha256=07f35de6fef2773d9f7f979d20040c00fe5b9907973db60594a884a4930e692c
   - from .exceptions import UsageError
@@ raw 2199-2199 sha256=5b3d0a375af65f05811eef6f248b526bff25b0714c631d555723626a568ac776
13 | from _pytest.outcomes import fail
@@ raw 2205-2205 sha256=24a5885954ef6858a9f81afd41a0b53dc215855c5804f015ba4d72b99aae3475
16 + from .exceptions import UsageError
@@ raw 2229-2229 sha256=7c06e7b1fdaf2d3c103c7965f0105c70f83435dfa9d043d15f41befb0a403e4a
20 | | from _pytest.config import ConftestImportFailure
@@ raw 2233-2233 sha256=a9e12fc890ea7e8ae63514564d54c8176293f75af81500a495fdc0e882eb5fe6
24 | | from _pytest.config.exceptions import UsageError
@@ raw 2252-2252 sha256=0fba50643dd8b8b043f2669beb8e88ab6f15a0ca8430bc6e2a8ed0b800fcb3d8
   - from _pytest.config import ConftestImportFailure
@@ raw 2255-2255 sha256=8540b2001e624d43c90bcb5238a39ffd7024906e981cd159aed51b820553f628
18 + from _pytest.config import Config, ConftestImportFailure, PytestPluginManager, hookimpl
@@ raw 2315-2315 sha256=44c1dde33a56dd4d745e992a11528d168cc3b0b6bcdb484cd66bc89f95c092d4
19 | | import traceback
@@ raw 2493-2493 sha256=9844816030d38d91b4a3e592a03e19121d94166b28d44d3feb84677a9baf4d45
70 | | from _pytest.outcomes import fail
@@ raw 2623-2623 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 2634-2634 sha256=cfd78413e29596dbffb54793d0255e2983a25dd4a9158d24ca84c068e602b25b
70 + from _pytest.outcomes import TEST_OUTCOME, fail, skip
@@ raw 2665-2665 sha256=bd904df1559d12c77358bce278eeaaaf576634e3579737b1bcf14d40b1ed3cbd
1346 |     def __tracebackhide__(e):
@@ raw 3096-3096 sha256=856b96d843f1ecbca06c576aee2a15f4cd479c01c5022155e05abdd0a74892fa
21 | | from types import TracebackType
@@ raw 3110-3110 sha256=7e906845beca3ea4c80418abce28ea9154ea17fa3a58df49e6094988a970886a
35 | | from _pytest.config import UsageError
@@ raw 3144-3144 sha256=c566310df9013e780a42e259bb9dfd6d8f53155d348c6f5dcca513105bf98a55
17 | from types import TracebackType
@@ raw 3159-3159 sha256=03ffb1247f96e01787487b0620aa77c39a7b087fdcecbdeb0926a8518cb16e27
   - from _pytest.config import UsageError
@@ raw 3162-3162 sha256=4a32fabcc944c0ad5902429fb241d1ee8ae37caf67a7d2f5af4c2d63f6e91c6c
25 +     UsageError,
@@ raw 3221-3221 sha256=96661b04bfe99be9ac4c98f66df767548d80e1e31e54f9bcbd53e18bb02737ad
N802 Function name `handleError` should be lowercase
@@ raw 3226-3226 sha256=9d515ec3e31b5c33b50fc7f1eb45c9f584bce1b8d42d4385a81dc24753ea6dff
416 |     def handleError(self, record: logging.LogRecord) -> None:
@@ raw 3229-3229 sha256=65301f7082d52e50511bd2ca6f943ad827bccb37be0c0cedda0ab53c7a665713
418 |             # Fail the test if the log message is bad (emit failed).
@@ raw 3233-3233 sha256=96661b04bfe99be9ac4c98f66df767548d80e1e31e54f9bcbd53e18bb02737ad
N802 Function name `handleError` should be lowercase
@@ raw 3238-3238 sha256=67e81c442a22e0efb616d291ec75b5162d3551cddb4e65fc969179b2ad6a4df5
913 |     def handleError(self, record: logging.LogRecord) -> None:
@@ raw 3245-3245 sha256=96661b04bfe99be9ac4c98f66df767548d80e1e31e54f9bcbd53e18bb02737ad
N802 Function name `handleError` should be lowercase
@@ raw 3250-3250 sha256=ceea187261cff851965730d2cbde48f46dba2b42390c231b1918f5a340cba241
972 |     def handleError(self, record: logging.LogRecord) -> None:
@@ raw 3257-3257 sha256=96661b04bfe99be9ac4c98f66df767548d80e1e31e54f9bcbd53e18bb02737ad
N802 Function name `handleError` should be lowercase
@@ raw 3262-3262 sha256=6aa436cb78e038a62ee2e68fbb9631b4d4f942fbc5094a52660c35448117a152
986 |     def handleError(self, record: logging.LogRecord) -> None:
@@ raw 3305-3305 sha256=54ccedb5af2e0339364008df7df3bafb86ace35fab0a601a6a8cb3f9daf28cd4
34 | | from _pytest.config import UsageError
@@ raw 3355-3355 sha256=03ffb1247f96e01787487b0620aa77c39a7b087fdcecbdeb0926a8518cb16e27
   - from _pytest.config import UsageError
@@ raw 3362-3362 sha256=7aa5a38d6c77d3f1fa711c56bbd2e602e9ec12cdba605278dd2e6ba756bcedbe
27 +     UsageError,
@@ raw 3432-3432 sha256=5ad81b92192c313f54322213590e58ecb49bc4d4a3f142b65d292269a067a174
27 | | from _pytest.config import UsageError
@@ raw 3462-3463 sha256=5b7561c61b1931004f4685ea00a67892aeb95f7cc97ec145c3426f1fd9fd8bbe
   - from _pytest.config import UsageError
12 + from _pytest.config import Config, ExitCode, UsageError, hookimpl
@@ raw 3560-3560 sha256=3a246f86a7c41de83750fafbff7238d89c0dab7180f590d415d5a0835d311cfc
31 | | from _pytest.outcomes import fail
@@ raw 3606-3606 sha256=01d84a9920820458728f9f472810ca122c0671629a479e560b59030ba04d2014
23 | from _pytest.outcomes import fail
@@ raw 3817-3818 sha256=2dba776ede46dc8d82f88f95e08c2d77d781e775776d01a3eee91d68913131aa
28 | | from _pytest._code.code import Traceback
29 | | from _pytest._code.code import TracebackStyle
@@ raw 3822-3822 sha256=fba6f997788f50eb409b7a0602dcd4a6f8fdf4bc864ba8c60624ed37e96a19f7
33 | | from _pytest.config import ConftestImportFailure
@@ raw 3828-3828 sha256=8a182ff3f9558acc5418e8ba3f36528d777a7397a5939dd0a5599334fcb30250
39 | | from _pytest.outcomes import fail
@@ raw 3861-3862 sha256=d7eb5069133a979418eab5eb5bf8149bb192486de5414d1f76893e2ef9586fe8
   - from _pytest._code.code import Traceback
   - from _pytest._code.code import TracebackStyle
@@ raw 3866-3866 sha256=0fba50643dd8b8b043f2669beb8e88ab6f15a0ca8430bc6e2a8ed0b800fcb3d8
   - from _pytest.config import ConftestImportFailure
@@ raw 3872-3872 sha256=e739bb96da4bd5c497e6eb00d90a1f19934a7732720b2bed57eb4dab712725d3
17 + from _pytest._code.code import ExceptionInfo, TerminalRepr, Traceback, TracebackStyle
@@ raw 3874-3874 sha256=21e12f5efb542024f0c20a1645811e487fe00b3add8dfade373dadd1c2d74c29
19 + from _pytest.config import Config, ConftestImportFailure
@@ raw 3877-3877 sha256=179be5fc15d7f17c077e5a6b9fdecccdc9b50bb87f6bd0c932efa8d5b38ba1f8
22 | from _pytest.outcomes import fail
@@ raw 3911-3911 sha256=15d6d7366a8bbfc143c53d246a97cc21a439a7af77cb8479f01e69d6eaa6c4e2
 2 |   """Submit failure or test session information to a pastebin service."""
@@ raw 4070-4070 sha256=dd6a6cc3ae4c928e6106e4703b0b51aa1e8fadfb47766417f8b6ac16ff4cd5aa
28 | | import traceback
@@ raw 4103-4103 sha256=7960c75574fd189dd65a0838a2305e59aa6c8d7407baefee5fb2d70bcd3bd946
61 | | from _pytest.outcomes import fail
@@ raw 4131-4131 sha256=19c7b066968779631ddcfa945c438fdba01bcd04d4a5ebeec759688bfb0fcd58
20 | import traceback
@@ raw 4180-4180 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 4188-4188 sha256=35694e53ebbd75ec6fbdb0f9c7906844300a0c731985488d21d6f924369029f7
48 + from _pytest.outcomes import fail, importorskip, skip
@@ raw 4240-4240 sha256=a79e9878106892f384d947511ebba7c74d2111a3101e88bcd352cca8f744ab30
1205 |                 traceback.print_exc()
@@ raw 4308-4308 sha256=e60e95797abe20d5d160fe6fa7ee71a38a09e09e22d35c0d798efce91391cce6
39 | | from _pytest._code import filter_traceback
@@ raw 4312-4312 sha256=7330de427059f666d3c0e23de416941e0a78af54bbe91eaf451c62e9bc5eafc2
43 | | from _pytest._code.code import Traceback
@@ raw 4325-4325 sha256=1ea574a7aa2668601bd6f8d8a17f70c54515cbce9b04884318789bd9ea327c8c
56 | | from _pytest.config import UsageError
@@ raw 4343-4343 sha256=3434f1e343f838ffc9c591a9d676be70fcd5cb3ca8c741ad272486ef8bd40f24
74 | | from _pytest.outcomes import fail
@@ raw 4347-4347 sha256=c7cedf16f6ec58775c7c5249b78b822b83f02f2c9359c77bc7ecde840b73f725
78 | | from _pytest.pathlib import ImportPathMismatchError
@@ raw 4395-4395 sha256=0f4ce4202f26c8af56ae67ec4f2ce1db8606d24ac23c3fc879ad27ad48aafa61
   - from _pytest._code import filter_traceback
@@ raw 4399-4399 sha256=f31fec3b88ccd4328fd4feb1f9c850de93edd7c48d4d4863062e4680c3e0947a
   - from _pytest._code.code import Traceback
@@ raw 4401-4402 sha256=d4db47ba053435ef4996ca252533393cbdbff757c257abcd64be2ea9618e2012
26 + from _pytest._code import filter_traceback, getfslineno
27 + from _pytest._code.code import ExceptionInfo, TerminalRepr, Traceback
@@ raw 4415-4415 sha256=03ffb1247f96e01787487b0620aa77c39a7b087fdcecbdeb0926a8518cb16e27
   - from _pytest.config import UsageError
@@ raw 4427-4427 sha256=4c0286eb99f1245be71978cd42634b4daa46fb06fd2ce24fcadc281bf91c60d5
40 + from _pytest.config import Config, UsageError, hookimpl
@@ raw 4454-4454 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 4458-4458 sha256=c3d24ce994be61308267d2e58c987d35e8941872e73cce5be590dd8b00ea3f05
   - from _pytest.pathlib import ImportPathMismatchError
@@ raw 4470-4471 sha256=3f0d4a6b8b510983e3f4276e08d3bf91f95890b2840a38f4a291a50bac48c9d3
61 + from _pytest.outcomes import fail, skip
62 + from _pytest.pathlib import ImportPathMismatchError, fnmatch_ex, import_path, scandir
@@ raw 4505-4505 sha256=24a5860f4c8b706a283cf0dd141d41786cafefce970bd9ec493c55027cf66a1d
22 | | from _pytest.outcomes import fail
@@ raw 4555-4555 sha256=34be58d2a8a784e6ce5b085735a1cc8810b972593b21d8a7826229bb3b733e2f
30 | |     # for some reason Sphinx does not play well with 'from types import TracebackType'
@@ raw 4571-4571 sha256=808831391799cff67a485728e6a6bfd24435b3fac1e1af16c4c1d0b2391b7665
27 |     # for some reason Sphinx does not play well with 'from types import TracebackType'
@@ raw 4610-4610 sha256=39114b467d20acc4e703036e4d1301c6189577fa03216ea3901a007a013b6ad3
11 | | from types import TracebackType
@@ raw 4627-4627 sha256=e2d8fe259454a2b3ef6f1fb7161c11ffcfc1b945057c9124cb906f803a820833
9  | from types import TracebackType
@@ raw 4667-4667 sha256=b0a681f0660bb3b091a02009a5d452b3c297f733f6d77b7680bcae37f6555db1
30 | | from _pytest.outcomes import fail
@@ raw 4673-4673 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 4675-4675 sha256=0b931c16dccccce2a53e8ad433191cf0abdae0d8c991b937b6247f7ce023036c
29 + from _pytest.outcomes import Exit, fail
@@ raw 4710-4710 sha256=64956eb61ddb0a7396dc75dcb4bdd03e813df1c8a3c1c00c9ae573181e8af2b6
29 | | from _pytest._code.code import ReprTraceback
@@ raw 4718-4718 sha256=192b82d67f779025945111a6bce7c2d2b96fb977345fbbca808df597d2b70a33
37 | | from _pytest.outcomes import fail
@@ raw 4753-4753 sha256=b9e8e872688c27589e4d57925048287e9297a0781250adc357d63e5c59b52006
   - from _pytest._code.code import ReprTraceback
@@ raw 4765-4765 sha256=0f0d1307a4dc6f98afbf4c14b65e8a282ba42d8701c1d53f5513a93e2537d77a
22 +     ReprTraceback,
@@ raw 4774-4774 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 4779-4779 sha256=f89d3610c4d30af400019f6bcb74260affaad78944b30cfd02dc92744a3cdb78
29 + from _pytest.outcomes import fail, skip
@@ raw 4805-4805 sha256=512c576e1b8ce2fef2c4e7216ce01afe767b97f676252c268775bbd1413d6cbc
21 | | from .reports import CollectErrorRepr
@@ raw 4842-4842 sha256=5f378ad5624b4916291ab3e28c18466f5dea3139257681de035388c532d0c06f
   - from .reports import CollectErrorRepr
@@ raw 4864-4864 sha256=85b00e612dd5eeacc4bbefcdb44f50f7eefebb214f573122506772432803ea0b
22 + from .reports import BaseReport, CollectErrorRepr, CollectReport, TestReport
@@ raw 4952-4952 sha256=9af3d10e23a120b27ac5cbb5a751c1aff6c9220c263268057bc2647eb694efd4
 2 |   """Support for skip/xfail functions and markers."""
@@ raw 4962-4962 sha256=462fc36d0ba589624f18a9e6a65c85c7edb84f46f7294a6028986cb630443353
12 | | import traceback
@@ raw 4969-4969 sha256=e0554760311c553907e2c905223c62f5c3f661ef72d84b61983f393decb5810e
19 | | from _pytest.outcomes import fail
@@ raw 4971-4971 sha256=51445faaab1e4ace5757d88c01d55976179364acc2675e02222da87fea2d24d9
21 | | from _pytest.outcomes import xfail
@@ raw 4985-4985 sha256=d07c7740d5a0e0627222d4a589af4110a11ce1ac39d92c212ea0789153b1cb7a
10 | import traceback
@@ raw 4994-4994 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 4996-4997 sha256=a9f02a66f4ad1ad784d44f90db0ff9723007505169cfce500d00de72885459fc
   - from _pytest.outcomes import xfail
17 + from _pytest.outcomes import fail, skip, xfail
@@ raw 5079-5079 sha256=6058e2c192c3e1f4922b770a1614c30b9e8520dbcd92671c474a65d545f6a99e
15 | | from types import TracebackType
@@ raw 5122-5122 sha256=c8a8d6347a168fc8c49ecd0da89f03b56e5da8266c5214a8e612a547453769bc
10 | from types import TracebackType
@@ raw 5284-5284 sha256=1000897b218758613e34485393e17ca669d5f89406ae4ea7a9e108a2461b6045
1413 |             "x": show_xfailed,
@@ raw 5324-5324 sha256=4c140c5334656ea5d474a7bc9e66a9a7314bab569e4510fb3e04c8f46fc7a917
 8 | | import traceback
@@ raw 5341-5341 sha256=fbf649afeef2509458d765b0c7d2db3509df7db66b7f06f0243a744a715bb3bd
7  | import traceback
@@ raw 5508-5508 sha256=aaa834ce120627dde45b0ca662ddda36eb43b75eb336ac1b25ea1c78925fd7f5
14 | | import traceback
@@ raw 5525-5525 sha256=3a246f86a7c41de83750fafbff7238d89c0dab7180f590d415d5a0835d311cfc
31 | | from _pytest.outcomes import fail
@@ raw 5527-5527 sha256=3e10e230851450ad549585ef36214a9694e5db5b577170680a7645f1458fe26f
33 | | from _pytest.outcomes import xfail
@@ raw 5547-5547 sha256=5d5829009e95615ad80903a782f1fde2855b048f62f707012ed793d01df3715a
8  | import traceback
@@ raw 5569-5569 sha256=76aa5a936661ae199a9547cb486657425d6b5ce9ad9bc605b10086fd8d05e6b7
   - from _pytest.outcomes import fail
@@ raw 5571-5571 sha256=65c2149a4c563958cedfe7c7cc052edab0a120ef68c48165cd2842eb5af991e2
   - from _pytest.outcomes import xfail
@@ raw 5581-5581 sha256=36b29edb71520cbd7b1c8ba3c1d9aa8b6292cd73196f37f41b84d6ff42288eef
23 + from _pytest.outcomes import exit, fail, skip, xfail
@@ raw 5592-5592 sha256=388a8862bc7b1b5f3e00fe3b040a54b66d943063c84b41b067c0ff79ac4afa05
47 | /     from types import TracebackType
@@ raw 5601-5601 sha256=615c77ac46287aa8a25ef383a2a9484e55c63dc56260825bb9c34b27e955a759
48 |     from types import TracebackType
@@ raw 5617-5617 sha256=2bcd702aba2f386d7cb372f75dde6705b3f85d44512fc6adb8414790067debd6
N802 Function name `addError` should be lowercase
@@ raw 5622-5622 sha256=5eac63eeae9772567ae8912d4919196937f13e2996b229df644187fdca078039
297 |     def addError(
@@ raw 5629-5629 sha256=3f793c9b14cb7dc153b9b147bb3be15c39180fa07ab51976e49871ed574eee60
N802 Function name `addFailure` should be lowercase
@@ raw 5634-5634 sha256=024c54679401912b6dc2afc18a2b9b4539bf347a5c65fb5b863552686317b0e6
307 |     def addFailure(
@@ raw 5653-5653 sha256=f608cb76354bb74163f0ec68eb719ba0ce27974c566c1d34b554044c497183db
N802 Function name `addExpectedFailure` should be lowercase
@@ raw 5658-5658 sha256=9d04061f03f3f9f3bbb790172d4153bf4b32d4972d4559ac3bb2216122234c6e
345 |     def addExpectedFailure(
@@ raw 5713-5713 sha256=223450332b71db2dc68d6b0cd5c06fa9484917a72f11b3f77d992299b121dd7d
421 |         return ntraceback
@@ raw 5742-5742 sha256=4c140c5334656ea5d474a7bc9e66a9a7314bab569e4510fb3e04c8f46fc7a917
 8 | | import traceback
@@ raw 5759-5759 sha256=fbf649afeef2509458d765b0c7d2db3509df7db66b7f06f0243a744a715bb3bd
7  | import traceback
@@ raw 6044-6044 sha256=6082e22057594e562fce3c7bc596c6e33defaddd900dfb02e0c23456fb2a5b8c
74 |       BrokenResourceError,
@@ raw 6071-6071 sha256=6082e22057594e562fce3c7bc596c6e33defaddd900dfb02e0c23456fb2a5b8c
74 |       BrokenResourceError,
@@ raw 6098-6098 sha256=6082e22057594e562fce3c7bc596c6e33defaddd900dfb02e0c23456fb2a5b8c
74 |       BrokenResourceError,
@@ raw 6119-6121 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6123-6123 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6134-6136 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6138-6138 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6141-6141 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6152-6154 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6156-6156 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6167-6169 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6171-6171 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6174-6174 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6185-6187 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6189-6189 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6200-6202 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6204-6204 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6207-6207 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6218-6220 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6222-6222 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6233-6235 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6237-6237 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6240-6240 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6251-6253 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6255-6255 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6266-6268 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6270-6270 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6273-6273 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6284-6286 sha256=9cfeef0fb6acf4796726da810397c10a005d1116354a945215bb2a986367efea
74 | |     BrokenResourceError,
75 | |     BusyResourceError,
76 | |     ClosedResourceError,
@@ raw 6288-6288 sha256=5349134825fdf53627745f55be1b1f7681d02fc271a2f038018bd7b1070cd2f7
78 | |     RunFinishedError,
@@ raw 6299-6301 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 6303-6303 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6306-6306 sha256=dfc769e3042fcb03b509a221322886afd43b61e11aae54200f40e56ce7b4efd3
73 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream, RunFinishedError, WouldBlock
@@ raw 6828-6828 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 6844-6844 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6849-6849 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 6863-6863 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 6879-6879 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6884-6884 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 6898-6898 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 6914-6914 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6919-6919 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 6933-6933 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 6949-6949 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6954-6954 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 6968-6968 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 6984-6984 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 6989-6989 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 7003-7003 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 7019-7019 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 7024-7024 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 7038-7038 sha256=7ec8c719375f3cb1a2149548e5c69c4f0c7461550df23f3cfa8be529777cafbc
59 | |     RunFinishedError,
@@ raw 7054-7054 sha256=835cc0775a11ca79f7e2c48b09507532b5ae769222cbca2f70afeff981be79cf
   -     RunFinishedError,
@@ raw 7059-7059 sha256=f4278e53b68ee69c691ed4f2663adcc3d19b95d2d654d755464a222ec5163ba7
55 + from anyio import CapacityLimiterStatistics, EventStatistics, LockStatistics, RunFinishedError, TaskInfo, WouldBlock, abc
@@ raw 7072-7072 sha256=6c1ffd4ad928d79bc3a74fe7a285f8ea33b5717b1a4adbe8c56868d5af84692d
66 |     BrokenResourceError,
@@ raw 7089-7091 sha256=a5d3aa26e1f26e4448f790190de8f1255338d6b3b14b1b5cdaedce042c38d95e
66 | |     BrokenResourceError,
67 | |     BusyResourceError,
68 | |     ClosedResourceError,
@@ raw 7102-7104 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 7107-7107 sha256=98ed6fa203134b5cf89d6bea0369b56844d1c80a9e73d983c8ae9ab92831508d
65 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream
@@ raw 7118-7120 sha256=a5d3aa26e1f26e4448f790190de8f1255338d6b3b14b1b5cdaedce042c38d95e
66 | |     BrokenResourceError,
67 | |     BusyResourceError,
68 | |     ClosedResourceError,
@@ raw 7131-7133 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 7136-7136 sha256=98ed6fa203134b5cf89d6bea0369b56844d1c80a9e73d983c8ae9ab92831508d
65 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream
@@ raw 7147-7149 sha256=a5d3aa26e1f26e4448f790190de8f1255338d6b3b14b1b5cdaedce042c38d95e
66 | |     BrokenResourceError,
67 | |     BusyResourceError,
68 | |     ClosedResourceError,
@@ raw 7160-7162 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 7165-7165 sha256=98ed6fa203134b5cf89d6bea0369b56844d1c80a9e73d983c8ae9ab92831508d
65 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream
@@ raw 7176-7178 sha256=a5d3aa26e1f26e4448f790190de8f1255338d6b3b14b1b5cdaedce042c38d95e
66 | |     BrokenResourceError,
67 | |     BusyResourceError,
68 | |     ClosedResourceError,
@@ raw 7189-7191 sha256=91a68892c4c8cbb957f37be19ea1d85099074bd38d8962f0ad72a2c137da91a4
   -     BrokenResourceError,
   -     BusyResourceError,
   -     ClosedResourceError,
@@ raw 7194-7194 sha256=98ed6fa203134b5cf89d6bea0369b56844d1c80a9e73d983c8ae9ab92831508d
65 + from anyio._core._exceptions import BrokenResourceError, BusyResourceError, ClosedResourceError, EndOfStream
@@ raw 7600-7600 sha256=128ec3832d40e62240f41caeb306f0559f41c42baf575b08e38ebdc5cfd0a09b
12 | from ._exceptions import BrokenResourceError
@@ raw 7608-7608 sha256=128ec3832d40e62240f41caeb306f0559f41c42baf575b08e38ebdc5cfd0a09b
12 | from ._exceptions import BrokenResourceError
@@ raw 7709-7709 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7717-7718 sha256=341ccaea4bf7c5d4e4740b51f22d9eddb73dc416d868a346dd84e2cf26e2111e
   - from .. import ConnectionFailed, to_thread
16 + from anyio import ConnectionFailed, to_thread
@@ raw 7728-7728 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7736-7737 sha256=341ccaea4bf7c5d4e4740b51f22d9eddb73dc416d868a346dd84e2cf26e2111e
   - from .. import ConnectionFailed, to_thread
16 + from anyio import ConnectionFailed, to_thread
@@ raw 7745-7745 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7764-7764 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7785-7785 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7804-7804 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7825-7825 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7844-7844 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7865-7865 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7884-7884 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7905-7905 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7924-7924 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7945-7945 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 7964-7964 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 7985-7985 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 8004-8004 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 8025-8025 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 8044-8044 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 8065-8065 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 8084-8084 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 8105-8105 sha256=3444f8b65092effe1821b79dba26e147455431eb50b32f1343854133313a9ece
16 |   from .. import ConnectionFailed, to_thread
@@ raw 8124-8124 sha256=1fc6bc2785deac08b5909868780ded8158bafbd5f3974131e93535b99918330c
16 | from .. import ConnectionFailed, to_thread
@@ raw 8316-8316 sha256=0e998c105f07a272268e6582a6531a08647f6953c800bbb3d5e43339224ba409
13 | from ._exceptions import BusyResourceError, NoEventLoopError
@@ raw 8335-8335 sha256=40b3326036814dcffb406b332ef54df01654ec76e1e90ca5267d9d6bff382c84
17 | from ._exceptions import TaskCancelled, TaskFailed, TaskNotFinished
@@ raw 8354-8354 sha256=40b3326036814dcffb406b332ef54df01654ec76e1e90ca5267d9d6bff382c84
17 | from ._exceptions import TaskCancelled, TaskFailed, TaskNotFinished
@@ raw 8855-8855 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8863-8864 sha256=1d729419c4b7585e43cdb0830ae136829502a4079b5f81255496ff0ff90146c9
   - from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
14 + from anyio import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8874-8874 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8882-8883 sha256=1d729419c4b7585e43cdb0830ae136829502a4079b5f81255496ff0ff90146c9
   - from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
14 + from anyio import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8893-8893 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8901-8902 sha256=1d729419c4b7585e43cdb0830ae136829502a4079b5f81255496ff0ff90146c9
   - from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
14 + from anyio import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8912-8912 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8920-8921 sha256=1d729419c4b7585e43cdb0830ae136829502a4079b5f81255496ff0ff90146c9
   - from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
14 + from anyio import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8929-8929 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8944-8944 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8961-8961 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8976-8976 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 8993-8993 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9008-9008 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9025-9025 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9040-9040 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9057-9057 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9072-9072 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9089-9089 sha256=85d253c91899a8dc2e8c09aa88bb73d0f6eb8c880a8918e8015fa3c68e293fd9
14 |   from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9104-9104 sha256=dd8b63feaca694f61cc6101ba3ae716ea087fd2a06bf19f90c5d6ce2fad668b5
14 | from .. import ClosedResourceError, DelimiterNotFound, EndOfStream, IncompleteRead
@@ raw 9124-9124 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9126-9126 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9140-9140 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9142-9142 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9148-9148 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9159-9159 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9161-9161 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9175-9175 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9177-9177 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9183-9183 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9194-9194 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9196-9196 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9210-9210 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9212-9212 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9218-9218 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9229-9229 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9231-9231 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9245-9245 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9247-9247 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9253-9253 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9264-9264 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9266-9266 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9280-9280 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9282-9282 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9288-9288 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9299-9299 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9301-9301 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9315-9315 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9317-9317 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9323-9323 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9334-9334 sha256=81b960865c33af2e9e06cb99a54e68c26153134c6c7b824ccbf21a28de3d8b66
16 | |     BrokenResourceError,
@@ raw 9336-9336 sha256=dead4b15fed6a519be3b31b89bceed5112e15a4147b05670d84274bd04400304
18 | |     ClosedResourceError,
@@ raw 9350-9350 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 9352-9352 sha256=c3f7900d0f0a17e25ecf1549705c16c9999efce104448fc57f3ccda2d831ff32
   -     ClosedResourceError,
@@ raw 9358-9358 sha256=f77058b98dcaafd31c7deda16e82a89ef2197e9ce34357227313cef89af0c3c8
15 + from anyio import BrokenResourceError, CancelScope, ClosedResourceError, EndOfStream, TypedAttributeSet, to_thread, typed_attribute
@@ raw 9421-9422 sha256=4dc8df7cddf36f6fbf3f907a6e2ced1de07d62cffa31745a2ff597704f555d4e
16 | |     BrokenResourceError,
17 | |     ClosedResourceError,
@@ raw 9434-9435 sha256=0bef05139b7c745d45c2d7ad8d2d89b4a47d6c17791c9e4c512ca87836fd1cfb
   -     BrokenResourceError,
   -     ClosedResourceError,
@@ raw 9439-9439 sha256=08aca2c169057b11a2ec0ab0046c02d492d5a0899e9de74ac0e9993c5032f5a7
15 + from anyio._core._exceptions import BrokenResourceError, ClosedResourceError, EndOfStream, WouldBlock
@@ raw 9450-9451 sha256=4dc8df7cddf36f6fbf3f907a6e2ced1de07d62cffa31745a2ff597704f555d4e
16 | |     BrokenResourceError,
17 | |     ClosedResourceError,
@@ raw 9463-9464 sha256=0bef05139b7c745d45c2d7ad8d2d89b4a47d6c17791c9e4c512ca87836fd1cfb
   -     BrokenResourceError,
   -     ClosedResourceError,
@@ raw 9468-9468 sha256=08aca2c169057b11a2ec0ab0046c02d492d5a0899e9de74ac0e9993c5032f5a7
15 + from anyio._core._exceptions import BrokenResourceError, ClosedResourceError, EndOfStream, WouldBlock
@@ raw 9479-9480 sha256=4dc8df7cddf36f6fbf3f907a6e2ced1de07d62cffa31745a2ff597704f555d4e
16 | |     BrokenResourceError,
17 | |     ClosedResourceError,
@@ raw 9492-9493 sha256=0bef05139b7c745d45c2d7ad8d2d89b4a47d6c17791c9e4c512ca87836fd1cfb
   -     BrokenResourceError,
   -     ClosedResourceError,
@@ raw 9497-9497 sha256=08aca2c169057b11a2ec0ab0046c02d492d5a0899e9de74ac0e9993c5032f5a7
15 + from anyio._core._exceptions import BrokenResourceError, ClosedResourceError, EndOfStream, WouldBlock
@@ raw 9508-9509 sha256=4dc8df7cddf36f6fbf3f907a6e2ced1de07d62cffa31745a2ff597704f555d4e
16 | |     BrokenResourceError,
17 | |     ClosedResourceError,
@@ raw 9521-9522 sha256=0bef05139b7c745d45c2d7ad8d2d89b4a47d6c17791c9e4c512ca87836fd1cfb
   -     BrokenResourceError,
   -     ClosedResourceError,
@@ raw 9526-9526 sha256=08aca2c169057b11a2ec0ab0046c02d492d5a0899e9de74ac0e9993c5032f5a7
15 + from anyio._core._exceptions import BrokenResourceError, ClosedResourceError, EndOfStream, WouldBlock
@@ raw 10271-10271 sha256=ca68a7cfa78d667e832fb7b13b31d56ecc51b04bed8bde961876d9069e7d911e
21 | |     BrokenResourceError,
@@ raw 10285-10285 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 10291-10291 sha256=3e687d3159b9c8c50952cd34a1d55caafa0d348a9b954a2c12316bcb19e44521
20 + from anyio import BrokenResourceError, EndOfStream, aclose_forcefully, get_cancelled_exc_class, to_thread
@@ raw 10302-10302 sha256=ca68a7cfa78d667e832fb7b13b31d56ecc51b04bed8bde961876d9069e7d911e
21 | |     BrokenResourceError,
@@ raw 10316-10316 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 10322-10322 sha256=3e687d3159b9c8c50952cd34a1d55caafa0d348a9b954a2c12316bcb19e44521
20 + from anyio import BrokenResourceError, EndOfStream, aclose_forcefully, get_cancelled_exc_class, to_thread
@@ raw 10333-10333 sha256=ca68a7cfa78d667e832fb7b13b31d56ecc51b04bed8bde961876d9069e7d911e
21 | |     BrokenResourceError,
@@ raw 10347-10347 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 10353-10353 sha256=3e687d3159b9c8c50952cd34a1d55caafa0d348a9b954a2c12316bcb19e44521
20 + from anyio import BrokenResourceError, EndOfStream, aclose_forcefully, get_cancelled_exc_class, to_thread
@@ raw 10364-10364 sha256=ca68a7cfa78d667e832fb7b13b31d56ecc51b04bed8bde961876d9069e7d911e
21 | |     BrokenResourceError,
@@ raw 10378-10378 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 10384-10384 sha256=3e687d3159b9c8c50952cd34a1d55caafa0d348a9b954a2c12316bcb19e44521
20 + from anyio import BrokenResourceError, EndOfStream, aclose_forcefully, get_cancelled_exc_class, to_thread
@@ raw 10395-10395 sha256=ca68a7cfa78d667e832fb7b13b31d56ecc51b04bed8bde961876d9069e7d911e
21 | |     BrokenResourceError,
@@ raw 10409-10409 sha256=040beac5e1f8532ee2d100983fb9b511d912a748f9c9934a7488e0ec0804a95c
   -     BrokenResourceError,
@@ raw 10415-10415 sha256=3e687d3159b9c8c50952cd34a1d55caafa0d348a9b954a2c12316bcb19e44521
20 + from anyio import BrokenResourceError, EndOfStream, aclose_forcefully, get_cancelled_exc_class, to_thread
@@ raw 10680-10680 sha256=aa8d41ba97ce7673d59fe26f25e89185824f4a6042ee7bda47954adac33b813a
380 |             from .. import fail_after
@@ raw 10688-10689 sha256=808b8e7233f4ad27424270ca204a5860c11796912792f7d16ddc674f09dfb71e
    -             from .. import fail_after
380 +             from anyio import fail_after
@@ raw 10919-10919 sha256=607615dd1e1c717e878f8b14dae188110ec26a063ce05eb8477ab02d4f0de9dd
8 | | from .exceptions import AttrsAttributeNotFoundError
@@ raw 10963-10966 sha256=be37e99323a5dc0ea81a73870b6e01ad4983631d189d7e1429b1b78670bcb568
33 | |     DefaultAlreadySetError,
34 | |     FrozenInstanceError,
35 | |     NotAnAttrsClassError,
36 | |     UnannotatedAttributeError,
@@ raw 10994-10994 sha256=d62b74e87d434376775902966ab2d0f5cc08d37567b5218831212eabca6c34c7
1013 |             raise ValueError(msg)
@@ raw 11025-11025 sha256=16a629d3c30004b9eff2ee73a142aba70b9f92751c5dc238566a12a8e50a6eb5
1484 |             raise TypeError(msg)
@@ raw 11169-11169 sha256=4b62cddcdd8291a9f2084030724bde8a9d34106423f27412ab9d9d18db5a8617
16 | | from .exceptions import NotCallableError
@@ raw 11177-11177 sha256=d3b78b85fb0bd777336b1a2bd99d46f257f7800a366c58a8a241089b2c96e167
15 | from .exceptions import NotCallableError
@@ raw 11424-11424 sha256=dc800d162db1735d03d5ee66d695e97a4b6eb9670148179310f440322b12ac21
35 | | from .exceptions import FileError as FileError
@@ raw 11428-11428 sha256=787de641d656d6a85864f1bd3a72d1516a973cd2cd8219fc0e23f909ace51b3c
39 | | from .exceptions import UsageError as UsageError
@@ raw 11506-11506 sha256=c34e539d8d320301e786944dfe57c11244a6eb2896642bf4c0afb043abea8918
20 | | from types import TracebackType
@@ raw 11690-11690 sha256=856b96d843f1ecbca06c576aee2a15f4cd479c01c5022155e05abdd0a74892fa
21 | | from types import TracebackType
@@ raw 11700-11700 sha256=ea54873b003c945df55cbc9ee475572c954b56fbfa8504255cd217ab59a87513
31 | | from .exceptions import NoArgsIsHelpError
@@ raw 11702-11702 sha256=85f8b0c403a3767824d7967c79f1bce1c903aa6097c04457fc86394165f14e36
33 | | from .exceptions import UsageError
@@ raw 11745-11745 sha256=08f5c9549682716c794ce42df04053202ac4050d5e0a77acd44125ceba89c1ad
   - from .exceptions import NoArgsIsHelpError
@@ raw 11747-11747 sha256=07f35de6fef2773d9f7f979d20040c00fe5b9907973db60594a884a4930e692c
   - from .exceptions import UsageError
@@ raw 11770-11770 sha256=e1bcdb2004d698d96a25c0aeffc3e1ac3f0050d39c76f8a984af2c42794e28af
27 +     NoArgsIsHelpError,
@@ raw 11772-11772 sha256=f055b82722f39ea8c4396d6f6d361bea8a8881b7051815ea9a4dfdb5aa95d5f0
29 +     UsageError,
@@ raw 11887-11887 sha256=c71a99a94b0a3f6be1af35640b41a48d5b0a4047b6e4f3cc55ce3ec5ef801e61
38 | | from .exceptions import UsageError
@@ raw 11900-11900 sha256=07f35de6fef2773d9f7f979d20040c00fe5b9907973db60594a884a4930e692c
   - from .exceptions import UsageError
@@ raw 11902-11902 sha256=3e97e0f53c8dea73bbeab75a9f01e576ce96a6463cab8bdd1e4913c3eb47b4dc
34 + from .exceptions import BadArgumentUsage, BadOptionUsage, NoSuchOption, UsageError
@@ raw 11984-11984 sha256=a78fd196c641b7ccc9123b5f92042a980128777acb44dba1b93383827d9f150d
19 | | from .exceptions import UsageError
@@ raw 12007-12007 sha256=07f35de6fef2773d9f7f979d20040c00fe5b9907973db60594a884a4930e692c
   - from .exceptions import UsageError
@@ raw 12009-12009 sha256=298e7ec0f56e559054b8f3af312b2e2d53b9435c3cb26bdf78db1117d4d1a0bf
16 + from .exceptions import Abort, UsageError
@@ raw 12035-12035 sha256=59c0666bcbd71c6ee8b5f52a7a6b73c01a85d98e7e33678236d9315830c0d3e2
12 | | from types import TracebackType
@@ raw 12133-12133 sha256=39114b467d20acc4e703036e4d1301c6189577fa03216ea3901a007a013b6ad3
11 | | from types import TracebackType
@@ raw 12153-12154 sha256=57251cd5f325f53c61cbe7712f4837e9a93ab3a6cd13a5945c072426cefb6e42
   - from types import TracebackType
10 + from types import ModuleType, TracebackType
@@ raw 12198-12198 sha256=2f71aca34ddfd37bda2b59f7cf698d424c91c28e88aa5f39d6ff0eb68708b7fa
23 | |     ERROR,
@@ raw 12207-12207 sha256=58cba7c85e9cda56d4c7188e4dd848e0e0759fb5ce609a5c60d90326a5dc07c5
32 | | from h11._util import LocalProtocolError, ProtocolError, RemoteProtocolError
@@ raw 12224-12224 sha256=eacc2a3eea9e6861216f7c6d26cfc25661f9558e54044b9320023a858685933b
23 |     ERROR,
@@ raw 12269-12269 sha256=53e6f788ba6ffb6799f6c23ae00d95d9834ab21b47317eab6c812f5f13cef1e0
34 | |     ERROR,
@@ raw 12276-12277 sha256=fa8ba8b4782764fc5d511d82ec5c7debf3c2cbe30bd75ed4a67c0458401dc00d
41 | |     LocalProtocolError,
42 | |     RemoteProtocolError,
@@ raw 12329-12329 sha256=89678963bf097bb1977623bbe55eec8f154a13adccf6ed937fa21c8ad40b3b59
15 | | from ._util import bytesify, LocalProtocolError, validate
@@ raw 12337-12338 sha256=334f42f026f7ffe404419b5768a4070aeef1ae30c36b0265488718f2f098a077
   - from ._util import bytesify, LocalProtocolError, validate
15 + from ._util import LocalProtocolError, bytesify, validate
@@ raw 12349-12349 sha256=5a8d9d16f710c6c0939d93c1353d36a86c74269d330cd5c3e8d21838958c8d7b
5 | | from ._util import bytesify, LocalProtocolError, validate
@@ raw 12361-12362 sha256=b37251d7817cef23f3cf693a6e260ed068e7448dcd4d5edb1e9b46c218c1fc0f
  - from ._util import bytesify, LocalProtocolError, validate
5 + from ._util import LocalProtocolError, bytesify, validate
@@ raw 12441-12441 sha256=459e74f11d5bc9e3ff8d2144a7b58efcbc9d56793dfc490cdec4742b10b7852f
116 | | from ._util import LocalProtocolError, Sentinel
@@ raw 12461-12461 sha256=6509ce12f461a4b8aa9966a86262b00c32b741aea7b9d09523d3dbf3572a3e45
116 | from ._util import LocalProtocolError, Sentinel
@@ raw 12749-12749 sha256=63b31815c2cdb09c8d39da4ea46c80284370cc7221c4aadaf5ab9d4b0017a399
225 |         ERROR: {},
@@ raw 12843-12843 sha256=c641c76d8b38b54157529246d57cd5435652206620cb0ea2a5c15bf534f1b77f
307 |         except KeyError:
@@ raw 12846-12846 sha256=a708fae055d2aad4039c4941b5dec0a049c833cc5c5bc9b0bf0ec15c9ffa56a8
309 |             raise LocalProtocolError(
@@ raw 12896-12896 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12913-12913 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12921-12921 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12931-12931 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12939-12939 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12949-12949 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12957-12957 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12966-12966 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12974-12975 sha256=b3e7b56470c71668267713b9a5024323878b2b57f3bdcf86cc1426335994e517
   - from .._exceptions import ConnectError, ConnectTimeout
11 + from httpcore._exceptions import ConnectError, ConnectTimeout
@@ raw 12985-12985 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 12993-12994 sha256=b3e7b56470c71668267713b9a5024323878b2b57f3bdcf86cc1426335994e517
   - from .._exceptions import ConnectError, ConnectTimeout
11 + from httpcore._exceptions import ConnectError, ConnectTimeout
@@ raw 13003-13003 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13011-13011 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13022-13022 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13030-13030 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13041-13041 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13049-13049 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13059-13059 sha256=63d94ae7ca448ee4350db76a9d74ec7b84ebe21a33a15669bc7df907fd69f1ee
11 | from .._exceptions import ConnectError, ConnectTimeout
@@ raw 13364-13366 sha256=e4b3c7eb79097b20ccd23bebea12581bc2581520fc5d422119b83159cd7ac069
15 | |     LocalProtocolError,
16 | |     RemoteProtocolError,
17 | |     WriteError,
@@ raw 13378-13380 sha256=84527c59941429e5ae28f29ca7f77804d2e7e2cb83b89a37fd242deb3f61d429
   -     LocalProtocolError,
   -     RemoteProtocolError,
   -     WriteError,
@@ raw 13383-13383 sha256=9f880097f91370d3c7f84790347ca8f2efba89911a4ad20c6b49968cb4a5d1b1
13 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError, WriteError, map_exceptions
@@ raw 13394-13396 sha256=e4b3c7eb79097b20ccd23bebea12581bc2581520fc5d422119b83159cd7ac069
15 | |     LocalProtocolError,
16 | |     RemoteProtocolError,
17 | |     WriteError,
@@ raw 13408-13410 sha256=84527c59941429e5ae28f29ca7f77804d2e7e2cb83b89a37fd242deb3f61d429
   -     LocalProtocolError,
   -     RemoteProtocolError,
   -     WriteError,
@@ raw 13413-13413 sha256=9f880097f91370d3c7f84790347ca8f2efba89911a4ad20c6b49968cb4a5d1b1
13 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError, WriteError, map_exceptions
@@ raw 13424-13426 sha256=e4b3c7eb79097b20ccd23bebea12581bc2581520fc5d422119b83159cd7ac069
15 | |     LocalProtocolError,
16 | |     RemoteProtocolError,
17 | |     WriteError,
@@ raw 13438-13440 sha256=84527c59941429e5ae28f29ca7f77804d2e7e2cb83b89a37fd242deb3f61d429
   -     LocalProtocolError,
   -     RemoteProtocolError,
   -     WriteError,
@@ raw 13443-13443 sha256=9f880097f91370d3c7f84790347ca8f2efba89911a4ad20c6b49968cb4a5d1b1
13 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError, WriteError, map_exceptions
@@ raw 13454-13456 sha256=e4b3c7eb79097b20ccd23bebea12581bc2581520fc5d422119b83159cd7ac069
15 | |     LocalProtocolError,
16 | |     RemoteProtocolError,
17 | |     WriteError,
@@ raw 13468-13470 sha256=84527c59941429e5ae28f29ca7f77804d2e7e2cb83b89a37fd242deb3f61d429
   -     LocalProtocolError,
   -     RemoteProtocolError,
   -     WriteError,
@@ raw 13473-13473 sha256=9f880097f91370d3c7f84790347ca8f2efba89911a4ad20c6b49968cb4a5d1b1
13 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError, WriteError, map_exceptions
@@ raw 13484-13486 sha256=e4b3c7eb79097b20ccd23bebea12581bc2581520fc5d422119b83159cd7ac069
15 | |     LocalProtocolError,
16 | |     RemoteProtocolError,
17 | |     WriteError,
@@ raw 13498-13500 sha256=84527c59941429e5ae28f29ca7f77804d2e7e2cb83b89a37fd242deb3f61d429
   -     LocalProtocolError,
   -     RemoteProtocolError,
   -     WriteError,
@@ raw 13503-13503 sha256=9f880097f91370d3c7f84790347ca8f2efba89911a4ad20c6b49968cb4a5d1b1
13 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError, WriteError, map_exceptions
@@ raw 13646-13647 sha256=5e6f97f5bc4ad00b005ac1dbcf6472377e64f8c1cb91e239dfaaec605980977d
18 | |     LocalProtocolError,
19 | |     RemoteProtocolError,
@@ raw 13658-13659 sha256=e0c000e25ce50504301b1850e7f137edfb2b76d873d19da3faef28688df65bee
   -     LocalProtocolError,
   -     RemoteProtocolError,
@@ raw 13661-13661 sha256=473089e2273ebdd66b8f6d815ffd5cccb45c4fd2cc46e8096f953aa52f47e122
16 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError
@@ raw 13672-13673 sha256=5e6f97f5bc4ad00b005ac1dbcf6472377e64f8c1cb91e239dfaaec605980977d
18 | |     LocalProtocolError,
19 | |     RemoteProtocolError,
@@ raw 13684-13685 sha256=e0c000e25ce50504301b1850e7f137edfb2b76d873d19da3faef28688df65bee
   -     LocalProtocolError,
   -     RemoteProtocolError,
@@ raw 13687-13687 sha256=473089e2273ebdd66b8f6d815ffd5cccb45c4fd2cc46e8096f953aa52f47e122
16 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError
@@ raw 13698-13699 sha256=5e6f97f5bc4ad00b005ac1dbcf6472377e64f8c1cb91e239dfaaec605980977d
18 | |     LocalProtocolError,
19 | |     RemoteProtocolError,
@@ raw 13710-13711 sha256=e0c000e25ce50504301b1850e7f137edfb2b76d873d19da3faef28688df65bee
   -     LocalProtocolError,
   -     RemoteProtocolError,
@@ raw 13713-13713 sha256=473089e2273ebdd66b8f6d815ffd5cccb45c4fd2cc46e8096f953aa52f47e122
16 + from httpcore._exceptions import ConnectionNotAvailable, LocalProtocolError, RemoteProtocolError
@@ raw 13721-13721 sha256=95801a32da6913d5d336caaa82fe2fa008ba86144ad26902b07bfce26ad0ca64
19 |     RemoteProtocolError,
@@ raw 13740-13740 sha256=95801a32da6913d5d336caaa82fe2fa008ba86144ad26902b07bfce26ad0ca64
19 |     RemoteProtocolError,
@@ raw 13759-13759 sha256=95801a32da6913d5d336caaa82fe2fa008ba86144ad26902b07bfce26ad0ca64
19 |     RemoteProtocolError,
@@ raw 13857-13857 sha256=21c788a911b664eb919dfe43e6ecfcdd7f0df440d35a884392f0cafc3a7efd06
 9 | from .._exceptions import ProxyError
@@ raw 13865-13865 sha256=74512f131bc59f6ef2886713014a090514dba8aea6f31e7303d82bd4af72a420
9 | from .._exceptions import ProxyError
@@ raw 13876-13876 sha256=21c788a911b664eb919dfe43e6ecfcdd7f0df440d35a884392f0cafc3a7efd06
 9 | from .._exceptions import ProxyError
@@ raw 13884-13884 sha256=74512f131bc59f6ef2886713014a090514dba8aea6f31e7303d82bd4af72a420
9 | from .._exceptions import ProxyError
@@ raw 13892-13892 sha256=21c788a911b664eb919dfe43e6ecfcdd7f0df440d35a884392f0cafc3a7efd06
 9 | from .._exceptions import ProxyError
@@ raw 13900-13901 sha256=b20dd8e9688da7d6ea2dcf2dcde40902ab6eafd01d8cc8b6af3e8df1055f99d3
   - from .._exceptions import ProxyError
9  + from httpcore._exceptions import ProxyError
@@ raw 13910-13910 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 13926-13926 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 13945-13945 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 13961-13961 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 13980-13980 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 13996-13996 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 14015-14015 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 14031-14031 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 14050-14050 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 14066-14066 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 14085-14085 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 14101-14101 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 14120-14120 sha256=b367e919c5a14819f41074f163455e15f5d0a6ddeb812365cb7fdd22368812ac
 9 |   from .._exceptions import ProxyError
@@ raw 14136-14136 sha256=ff099e239c2c675784d8dbe406ec6eee6202d2cd3a42221a5cf5cf03ed42b5f8
9  | from .._exceptions import ProxyError
@@ raw 14596-14596 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 14613-14613 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 14621-14621 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 14631-14631 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 14639-14639 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 14648-14648 sha256=9bda6e692397143a9ec9d213a2478f1eccab2197be980095118ba330bf087288
10 | from .._exceptions import ConnectionNotAvailable, ProxyError
@@ raw 56790-56790 sha256=c351902c33d00de5b3c057a3a78bca67a473d72a359ab7625fd0a26fdabb2872
make: *** [Makefile:77: lint] Error 1
@@ cut 55020 lines; see raw
failures-elided: 1217 raw: 14656-56788
