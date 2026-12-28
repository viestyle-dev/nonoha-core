window.BENCHMARK_DATA = {
  "lastUpdate": 1798451730941,
  "repoUrl": "https://github.com/viestyle-dev/nonoha-core",
  "entries": {
    "nonoha-core Benchmark (macos-latest)": [
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "distinct": true,
          "id": "8398b8c4f777e11808753c21601d2af0f24b4777",
          "message": "publish",
          "timestamp": "2026-10-14T12:42:58+09:00",
          "tree_id": "f4924a3b92d58a5b7694df5292eb455c88572644",
          "url": "https://github.com/viestyle-dev/nonoha-core-pub/commit/8398b8c4f777e11808753c21601d2af0f24b4777"
        },
        "date": 1793155060142,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 103072.0034700843,
            "unit": "iter/sec",
            "range": "stddev: 0.00005386163566909367",
            "extra": "mean: 9.70195558768042 usec\nrounds: 145455"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 100903.53424831721,
            "unit": "iter/sec",
            "range": "stddev: 0.00002034450505847351",
            "extra": "mean: 9.91045563913612 usec\nrounds: 150944"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 5201.25071679328,
            "unit": "iter/sec",
            "range": "stddev: 0.000019118998582641305",
            "extra": "mean: 192.26144911094164 usec\nrounds: 5905"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 1057855.3279560148,
            "unit": "iter/sec",
            "range": "stddev: 1.2602079629929535e-7",
            "extra": "mean: 945.3088466568078 nsec\nrounds: 116496"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 127130.81021848632,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012716064528690903",
            "extra": "mean: 7.865913843240717 usec\nrounds: 139548"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 248.84604408150884,
            "unit": "iter/sec",
            "range": "stddev: 0.00010644864607886766",
            "extra": "mean: 4.018548913208574 msec\nrounds: 265"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1745032.7237174336,
            "unit": "iter/sec",
            "range": "stddev: 6.49091164001113e-8",
            "extra": "mean: 573.0551561631501 nsec\nrounds: 192013"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 415526.6508706746,
            "unit": "iter/sec",
            "range": "stddev: 1.1559948715392617e-7",
            "extra": "mean: 2.4065845064443443 usec\nrounds: 42934"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1933367.0217491216,
            "unit": "iter/sec",
            "range": "stddev: 4.3552290794936555e-8",
            "extra": "mean: 517.2323665148122 nsec\nrounds: 186047"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 10748573.410429033,
            "unit": "iter/sec",
            "range": "stddev: 5.586015897052336e-9",
            "extra": "mean: 93.03560219717242 nsec\nrounds: 111633"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 245499.8889361858,
            "unit": "iter/sec",
            "range": "stddev: 5.065125138692267e-7",
            "extra": "mean: 4.073321598365104 usec\nrounds: 133334"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 375.15919025072213,
            "unit": "iter/sec",
            "range": "stddev: 0.00019735633966505117",
            "extra": "mean: 2.6655351274526726 msec\nrounds: 408"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1231.465838784951,
            "unit": "iter/sec",
            "range": "stddev: 0.00006482434755591013",
            "extra": "mean: 812.0403900011297 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 14437.669231828084,
            "unit": "iter/sec",
            "range": "stddev: 0.00000272793447898443",
            "extra": "mean: 69.26325738197986 usec\nrounds: 14935"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 942327.34768693,
            "unit": "iter/sec",
            "range": "stddev: 7.542700983822108e-8",
            "extra": "mean: 1.061202354420442 usec\nrounds: 98368"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 179346.40350550375,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010204061648828516",
            "extra": "mean: 5.575801802846368 usec\nrounds: 117648"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 243684.4378366305,
            "unit": "iter/sec",
            "range": "stddev: 2.505368960858673e-7",
            "extra": "mean: 4.103667878333758 usec\nrounds: 128337"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 237191.16154420597,
            "unit": "iter/sec",
            "range": "stddev: 3.028390689244803e-7",
            "extra": "mean: 4.2160086973292525 usec\nrounds: 123717"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "distinct": true,
          "id": "592bfd54de8fcfb64cbb0f7bcac705dc0304dbcf",
          "message": "Release v1.0.0",
          "timestamp": "2026-11-04T09:07:51+09:00",
          "tree_id": "49687d99694fd826331f9758ce0d1e8a9e5c9890",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/592bfd54de8fcfb64cbb0f7bcac705dc0304dbcf"
        },
        "date": 1793751020910,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 75728.65475151085,
            "unit": "iter/sec",
            "range": "stddev: 0.00004084871100953017",
            "extra": "mean: 13.205041120581228 usec\nrounds: 123077"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 85529.1870957835,
            "unit": "iter/sec",
            "range": "stddev: 0.000012453881843968036",
            "extra": "mean: 11.691915169030047 usec\nrounds: 131874"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 4111.266312748901,
            "unit": "iter/sec",
            "range": "stddev: 0.000045499660370649405",
            "extra": "mean: 243.234060731856 usec\nrounds: 5302"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 866253.4908059275,
            "unit": "iter/sec",
            "range": "stddev: 6.660678765026628e-7",
            "extra": "mean: 1.154396502425254 usec\nrounds: 101699"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 86512.72474943106,
            "unit": "iter/sec",
            "range": "stddev: 0.000021957603628534378",
            "extra": "mean: 11.558993233611872 usec\nrounds: 120005"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 125.15646969021307,
            "unit": "iter/sec",
            "range": "stddev: 0.0033224341611578167",
            "extra": "mean: 7.989998459330126 msec\nrounds: 209"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1133512.4028936578,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022148607722788485",
            "extra": "mean: 882.2135491831928 nsec\nrounds: 172682"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 209385.46609673183,
            "unit": "iter/sec",
            "range": "stddev: 0.00001791411673359491",
            "extra": "mean: 4.775880669473116 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 971077.5635563913,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019203049152263753",
            "extra": "mean: 1.029783858189133 usec\nrounds: 172682"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 4638169.0386382565,
            "unit": "iter/sec",
            "range": "stddev: 3.3422069483384296e-7",
            "extra": "mean: 215.6023188610509 nsec\nrounds: 91601"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 114726.64631962265,
            "unit": "iter/sec",
            "range": "stddev: 0.00001543441282438734",
            "extra": "mean: 8.716370887492435 usec\nrounds: 112158"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 171.42819949489657,
            "unit": "iter/sec",
            "range": "stddev: 0.0020627186563605257",
            "extra": "mean: 5.833345989437228 msec\nrounds: 284"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 605.6290238066721,
            "unit": "iter/sec",
            "range": "stddev: 0.0005695244031100955",
            "extra": "mean: 1.6511758200003612 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 6169.003573046495,
            "unit": "iter/sec",
            "range": "stddev: 0.00012164285061689453",
            "extra": "mean: 162.1007328264783 usec\nrounds: 11311"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 340315.9787661777,
            "unit": "iter/sec",
            "range": "stddev: 0.000007270660256475223",
            "extra": "mean: 2.938445628164561 usec\nrounds: 75712"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 92024.35759454408,
            "unit": "iter/sec",
            "range": "stddev: 0.00001743800630180978",
            "extra": "mean: 10.86668819146734 usec\nrounds: 109099"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 125833.16656029916,
            "unit": "iter/sec",
            "range": "stddev: 0.000034851876998642655",
            "extra": "mean: 7.947030400135411 usec\nrounds: 101266"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 146239.4899431501,
            "unit": "iter/sec",
            "range": "stddev: 0.000007407058420187967",
            "extra": "mean: 6.838098248214248 usec\nrounds: 107147"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "bd7854e1e3d2b31947542bc9e037b6445ec9fea7",
          "message": "Feature/inspector (#1)\n\n* feat: inspector\n\n* fix: update version to 1.1.0.dev0 in pyproject.toml\n\n* feat: add environment management and node documentation\n\n* improve performance\n\n* feat: enhance ClockNode and add WaveGeneratorNode with comprehensive tests\n\n* Enhance nonoha-core with various improvements and fixes\n\n- Refactor `reduce_values` in `reduce.py` to improve memory management and ensure proper handling of array ownership during reductions.\n- Introduce `ErrorLog` in `time_nodes.py` to capture and log errors without halting the clock node's operation.\n- Add checks for NaN and infinite values in `wave_generator.py` to prevent invalid states from persisting in the integral calculations.\n- Optimize byte serialization in `port.py` for numeric types, reducing unnecessary copies and improving performance.\n- Extend tests in `test_environment.py` to cover additional reserved environment variable names.\n- Implement new tests for `ErrorLog` functionality in `test_error_log.py`, ensuring proper logging behavior under error conditions.\n- Enhance `test_inspection.py` with scenarios to validate sample dispatching and buffer reuse in the inspector.\n- Add tests in `test_time_nodes.py` to verify that clock functionality remains intact despite downstream node failures.\n- Introduce tests in `test_wave_generator.py` to ensure that NaN values in frequency modulation do not affect subsequent calculations.\n- Update version in `uv.lock` to 1.1.0.dev0 to reflect the latest changes and improvements.\n\n* Refactor port encoding and add comprehensive tests for inspection\n\n- Renamed internal constants for clarity: _WIRE_DTYPES to WIRE_DTYPES and _SHAPE_STRUCTS to SHAPE_STRUCTS.\n- Updated the `port_values_to_bytes` function to use the new constant names.\n- Introduced a new reference test suite in `inspection_reference.py` to ensure the encoding consistency of reduced values.\n- Enhanced existing tests in `test_inspection.py` to validate the behavior of the reduction process and added checks for flags.\n- Created a new test file `test_inspection_encoding.py` to verify that the encoded frames match expected byte sequences for various input cases.\n- Added tests for handling large data, dimensionality issues, and ensuring that owned values are not unnecessarily copied during processing.\n\n* Refactor probe and reduce modules for improved sample handling and memory management\n\n- Introduced state management for probe entries with IDLE, ASKED, and HELD states.\n- Replaced 'armed' flag with state management in the Probe class.\n- Enhanced the Accumulator class to track item sizes and calculate held bytes.\n- Refactored reduce_values function to utilize a new _Slot class for better organization of sample data.\n- Implemented common stride calculation for efficient memory usage in reduce_values.\n- Improved error handling for oversized samples with detailed reporting on dimensions and sizes.",
          "timestamp": "2026-11-18T23:40:04+09:00",
          "tree_id": "b2aed50f6cf892c2d90689f333df81f72a892f6c",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/bd7854e1e3d2b31947542bc9e037b6445ec9fea7"
        },
        "date": 1795012937126,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 67006.85619866592,
            "unit": "iter/sec",
            "range": "stddev: 0.000027593940002482355",
            "extra": "mean: 14.923845957421738 usec\nrounds: 127666"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 92472.81794915286,
            "unit": "iter/sec",
            "range": "stddev: 0.000019360883161636102",
            "extra": "mean: 10.813988609602665 usec\nrounds: 128354"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3444.952492882057,
            "unit": "iter/sec",
            "range": "stddev: 0.0001557422769839076",
            "extra": "mean: 290.27976497968984 usec\nrounds: 5157"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 694787.9303472087,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013074038177003302",
            "extra": "mean: 1.4392880997519353 usec\nrounds: 103897"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 86204.9466090409,
            "unit": "iter/sec",
            "range": "stddev: 0.000018038465803813353",
            "extra": "mean: 11.600262390222548 usec\nrounds: 120599"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 177.50121611467614,
            "unit": "iter/sec",
            "range": "stddev: 0.0015101040868595321",
            "extra": "mean: 5.6337642180093095 msec\nrounds: 211"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1336217.5247415593,
            "unit": "iter/sec",
            "range": "stddev: 0.000001734550635939938",
            "extra": "mean: 748.3811441506115 nsec\nrounds: 172652"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 311263.85484243726,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017550591969219853",
            "extra": "mean: 3.2127083965666468 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1361057.6828061114,
            "unit": "iter/sec",
            "range": "stddev: 4.807377226980446e-7",
            "extra": "mean: 734.7227179516448 nsec\nrounds: 172652"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 7879045.368585127,
            "unit": "iter/sec",
            "range": "stddev: 6.250293329197612e-8",
            "extra": "mean: 126.91892903516369 nsec\nrounds: 91609"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 196418.00220261313,
            "unit": "iter/sec",
            "range": "stddev: 0.000021582902097152655",
            "extra": "mean: 5.091183032034199 usec\nrounds: 112677"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 213.39810370829878,
            "unit": "iter/sec",
            "range": "stddev: 0.004177726523401131",
            "extra": "mean: 4.68607725477699 msec\nrounds: 314"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 663.6764547023091,
            "unit": "iter/sec",
            "range": "stddev: 0.0005840313378488579",
            "extra": "mean: 1.506758289999226 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 7602.711200598597,
            "unit": "iter/sec",
            "range": "stddev: 0.00020829118685505288",
            "extra": "mean: 131.53202503881315 usec\nrounds: 12221"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 739494.2228332591,
            "unit": "iter/sec",
            "range": "stddev: 0.000006151114352645664",
            "extra": "mean: 1.3522756082781633 usec\nrounds: 94118"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 191252.18340065068,
            "unit": "iter/sec",
            "range": "stddev: 0.00005265321326792037",
            "extra": "mean: 5.228698476634478 usec\nrounds: 166667"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 208411.1722393038,
            "unit": "iter/sec",
            "range": "stddev: 0.000019621742456830815",
            "extra": "mean: 4.798207261421527 usec\nrounds: 146349"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 199178.51585484532,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036695929384690724",
            "extra": "mean: 5.020621806062491 usec\nrounds: 121833"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "388cf207f851c48c6dfffd4471a0455e31e8610f",
          "message": "Merge pull request #2 from viestyle-dev/feature/editor-tuning\n\nInspector: Enhance activity reporting with rate calculations and stop…",
          "timestamp": "2026-11-19T13:28:29+09:00",
          "tree_id": "5685aa697c8899d581619856ce1e7822b9a2b35e",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/388cf207f851c48c6dfffd4471a0455e31e8610f"
        },
        "date": 1795062654547,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 73286.16945535508,
            "unit": "iter/sec",
            "range": "stddev: 0.000019627616283327393",
            "extra": "mean: 13.64513942305562 usec\nrounds: 123717"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 95013.91224829323,
            "unit": "iter/sec",
            "range": "stddev: 0.000009306711418886461",
            "extra": "mean: 10.524774491831993 usec\nrounds: 129033"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 2761.623980980378,
            "unit": "iter/sec",
            "range": "stddev: 0.00031321051830055966",
            "extra": "mean: 362.10577793614016 usec\nrounds: 4913"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 624511.3345726389,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021093872079312517",
            "extra": "mean: 1.6012519623591652 usec\nrounds: 100848"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 100685.92930521978,
            "unit": "iter/sec",
            "range": "stddev: 0.000007200890470715356",
            "extra": "mean: 9.931874363185303 usec\nrounds: 123077"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 160.50651929801202,
            "unit": "iter/sec",
            "range": "stddev: 0.004435384984223416",
            "extra": "mean: 6.230276529411885 msec\nrounds: 204"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1216683.5538054162,
            "unit": "iter/sec",
            "range": "stddev: 8.623128359886168e-7",
            "extra": "mean: 821.9064002898416 nsec\nrounds: 173914"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 297288.5849276104,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021041150820653725",
            "extra": "mean: 3.3637349387077857 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1351520.634614539,
            "unit": "iter/sec",
            "range": "stddev: 0.00000406296575348693",
            "extra": "mean: 739.9073120960901 nsec\nrounds: 176461"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 7889263.87010267,
            "unit": "iter/sec",
            "range": "stddev: 3.141263217544278e-7",
            "extra": "mean: 126.75453837838236 nsec\nrounds: 91601"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 174135.94081392497,
            "unit": "iter/sec",
            "range": "stddev: 0.000005054666404887253",
            "extra": "mean: 5.742639889995838 usec\nrounds: 120005"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 219.8695906912846,
            "unit": "iter/sec",
            "range": "stddev: 0.0014537186364564471",
            "extra": "mean: 4.5481505507693605 msec\nrounds: 325"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 709.8489504605627,
            "unit": "iter/sec",
            "range": "stddev: 0.0005051842360620491",
            "extra": "mean: 1.408750410000863 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8008.406097072273,
            "unit": "iter/sec",
            "range": "stddev: 0.00024123741162760236",
            "extra": "mean: 124.86879260101229 usec\nrounds: 12353"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 623670.5906847923,
            "unit": "iter/sec",
            "range": "stddev: 0.000002332001182562258",
            "extra": "mean: 1.6034105422576492 usec\nrounds: 93756"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 196190.05893858644,
            "unit": "iter/sec",
            "range": "stddev: 0.000012127582494948764",
            "extra": "mean: 5.097098218992996 usec\nrounds: 169005"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 181499.63292149297,
            "unit": "iter/sec",
            "range": "stddev: 0.000011276913187228138",
            "extra": "mean: 5.509653016392305 usec\nrounds: 145455"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 176544.08282537563,
            "unit": "iter/sec",
            "range": "stddev: 0.000012194146396503175",
            "extra": "mean: 5.664307656174045 usec\nrounds: 118218"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "distinct": true,
          "id": "690f9e8d3af6a456c5d28b14cf9d509d3cfcd197",
          "message": "README.md: Update ecosystem section with detailed layers and links; pyproject.toml and uv.lock: bump version to 1.1.0",
          "timestamp": "2026-11-20T02:56:53+09:00",
          "tree_id": "045a2d1c72227b7f23ca4a829321c18cab9752ae",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/690f9e8d3af6a456c5d28b14cf9d509d3cfcd197"
        },
        "date": 1795111157251,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 66198.94307091946,
            "unit": "iter/sec",
            "range": "stddev: 0.00005323542259515965",
            "extra": "mean: 15.105981358776258 usec\nrounds: 124348"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 61259.268546176776,
            "unit": "iter/sec",
            "range": "stddev: 0.00010514731788701398",
            "extra": "mean: 16.324060403140585 usec\nrounds: 129033"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3053.730471023192,
            "unit": "iter/sec",
            "range": "stddev: 0.00019471443588168203",
            "extra": "mean: 327.4683242312924 usec\nrounds: 4944"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 669333.055112007,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024445799017460146",
            "extra": "mean: 1.494024525402619 usec\nrounds: 103456"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 82901.03342764925,
            "unit": "iter/sec",
            "range": "stddev: 0.00001671310432689533",
            "extra": "mean: 12.062575804591583 usec\nrounds: 121833"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 109.60318238980446,
            "unit": "iter/sec",
            "range": "stddev: 0.004342796855416726",
            "extra": "mean: 9.123822668246012 msec\nrounds: 211"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1328612.2820918509,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011886326382064293",
            "extra": "mean: 752.6650276223462 nsec\nrounds: 172682"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 269331.298491169,
            "unit": "iter/sec",
            "range": "stddev: 0.00000291666703293016",
            "extra": "mean: 3.7128993384806654 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1111593.3316940924,
            "unit": "iter/sec",
            "range": "stddev: 0.000008373152683989202",
            "extra": "mean: 899.6095707735012 nsec\nrounds: 172682"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6328048.343900372,
            "unit": "iter/sec",
            "range": "stddev: 4.2531753352365774e-7",
            "extra": "mean: 158.02660562223394 nsec\nrounds: 91955"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 147863.93301099807,
            "unit": "iter/sec",
            "range": "stddev: 0.000006689040356186968",
            "extra": "mean: 6.762974443034871 usec\nrounds: 111633"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 212.65992204239012,
            "unit": "iter/sec",
            "range": "stddev: 0.0023089907681183835",
            "extra": "mean: 4.7023434900002785 msec\nrounds: 300"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 726.0400274725065,
            "unit": "iter/sec",
            "range": "stddev: 0.0005455938985943407",
            "extra": "mean: 1.3773345299999562 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 7829.1674140214645,
            "unit": "iter/sec",
            "range": "stddev: 0.0001059346111470256",
            "extra": "mean: 127.72750244286173 usec\nrounds: 11462"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 656792.5320308973,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018411961124147496",
            "extra": "mean: 1.5225508074945555 usec\nrounds: 94118"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 192079.98190405895,
            "unit": "iter/sec",
            "range": "stddev: 0.000017993880987476705",
            "extra": "mean: 5.206164588767428 usec\nrounds: 176461"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 208895.65938047497,
            "unit": "iter/sec",
            "range": "stddev: 0.000010544664717377677",
            "extra": "mean: 4.787078884097999 usec\nrounds: 147254"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 159116.3108162317,
            "unit": "iter/sec",
            "range": "stddev: 0.00005504464582003858",
            "extra": "mean: 6.28471081858434 usec\nrounds: 118232"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "distinct": true,
          "id": "c51e63a19c23265c6ee2525dcdbd22721d3041a3",
          "message": "Enhance node properties and initialization across various mathematical, random, script, statistics, string, time, trigonometric, and window nodes\n\n- Introduced `PROPERTIES` for nodes to define input types, shapes, and other parameters.\n- Updated constructors to initialize properties from the `PROPERTIES` dictionary.\n- Removed redundant property assignments after initialization.\n- Added tests to ensure all built-in nodes declare their properties correctly.\n- Bumped version to 1.2.0 in `uv.lock`.",
          "timestamp": "2026-11-20T14:13:50+09:00",
          "tree_id": "d37c6edfeffa61ad2ee83ca10195f69f0106b6b9",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/c51e63a19c23265c6ee2525dcdbd22721d3041a3"
        },
        "date": 1795151772726,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 73084.23005448814,
            "unit": "iter/sec",
            "range": "stddev: 0.000014952460717261411",
            "extra": "mean: 13.68284237590582 usec\nrounds: 128337"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 71011.35884067728,
            "unit": "iter/sec",
            "range": "stddev: 0.00002737191489876953",
            "extra": "mean: 14.082254111537607 usec\nrounds: 135594"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3605.0601951869594,
            "unit": "iter/sec",
            "range": "stddev: 0.00014270725240236694",
            "extra": "mean: 277.387878664295 usec\nrounds: 5151"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 701416.8556763045,
            "unit": "iter/sec",
            "range": "stddev: 0.000022142485300828345",
            "extra": "mean: 1.4256857272638188 usec\nrounds: 103456"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 84889.78447766408,
            "unit": "iter/sec",
            "range": "stddev: 0.000013865695923256796",
            "extra": "mean: 11.779980431722224 usec\nrounds: 126327"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 173.56309892758054,
            "unit": "iter/sec",
            "range": "stddev: 0.0008454864930362917",
            "extra": "mean: 5.761593369666967 msec\nrounds: 211"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1410290.9605844712,
            "unit": "iter/sec",
            "range": "stddev: 4.493174767079704e-7",
            "extra": "mean: 709.0735372690613 nsec\nrounds: 170213"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 274616.0287160631,
            "unit": "iter/sec",
            "range": "stddev: 0.00006421949827425018",
            "extra": "mean: 3.6414480417453765 usec\nrounds: 181819"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1163184.0943283075,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012217562696756375",
            "extra": "mean: 859.7091422380748 nsec\nrounds: 172682"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 7315154.251278088,
            "unit": "iter/sec",
            "range": "stddev: 1.201429211539035e-7",
            "extra": "mean: 136.70251721968677 nsec\nrounds: 91609"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 179861.69910525595,
            "unit": "iter/sec",
            "range": "stddev: 0.000009014909581236384",
            "extra": "mean: 5.559827383898977 usec\nrounds: 116510"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 236.71577042520244,
            "unit": "iter/sec",
            "range": "stddev: 0.002036563790658925",
            "extra": "mean: 4.224475615645475 msec\nrounds: 294"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 818.1668449840423,
            "unit": "iter/sec",
            "range": "stddev: 0.00018944927396618978",
            "extra": "mean: 1.2222445900010825 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8478.291532963738,
            "unit": "iter/sec",
            "range": "stddev: 0.0000713768555341823",
            "extra": "mean: 117.94829136412488 usec\nrounds: 11429"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 567526.9582744914,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020531850481619197",
            "extra": "mean: 1.7620308346945364 usec\nrounds: 94118"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 199873.95052648417,
            "unit": "iter/sec",
            "range": "stddev: 0.00004160646268381678",
            "extra": "mean: 5.0031532241491155 usec\nrounds: 171409"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 197588.30000936327,
            "unit": "iter/sec",
            "range": "stddev: 0.000006644591842084998",
            "extra": "mean: 5.061028410855361 usec\nrounds: 145455"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 151141.40874716677,
            "unit": "iter/sec",
            "range": "stddev: 0.000010821645621745425",
            "extra": "mean: 6.616320492769958 usec\nrounds: 118232"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "distinct": true,
          "id": "08e7dff6fb22fa487383c384147f202f116a8bb9",
          "message": "Bump version to 1.2.1 and enhance GraphProxyNode input/output synchronization",
          "timestamp": "2026-11-20T22:42:36+09:00",
          "tree_id": "83f75a979596f5f0a0a6231003e2099f39043caf",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/08e7dff6fb22fa487383c384147f202f116a8bb9"
        },
        "date": 1795182303574,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 74808.4684890788,
            "unit": "iter/sec",
            "range": "stddev: 0.00008722304608453033",
            "extra": "mean: 13.367470557775002 usec\nrounds: 123717"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 74724.17526326557,
            "unit": "iter/sec",
            "range": "stddev: 0.000026603760693677844",
            "extra": "mean: 13.382549843833475 usec\nrounds: 129033"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3574.043582571029,
            "unit": "iter/sec",
            "range": "stddev: 0.00023694159047486804",
            "extra": "mean: 279.79513313059226 usec\nrounds: 4935"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 700239.7890610552,
            "unit": "iter/sec",
            "range": "stddev: 0.000004339789792130024",
            "extra": "mean: 1.4280822307182015 usec\nrounds: 102998"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 60976.964572655306,
            "unit": "iter/sec",
            "range": "stddev: 0.00003979206209965655",
            "extra": "mean: 16.39963561663486 usec\nrounds: 121213"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 98.71463214441916,
            "unit": "iter/sec",
            "range": "stddev: 0.005850733444963573",
            "extra": "mean: 10.130210469072138 msec\nrounds: 194"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1023683.0046692289,
            "unit": "iter/sec",
            "range": "stddev: 0.000009428251317030461",
            "extra": "mean: 976.8649039191806 nsec\nrounds: 173914"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 198095.28107898988,
            "unit": "iter/sec",
            "range": "stddev: 0.00005671998990449639",
            "extra": "mean: 5.0480758277187485 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1080477.376865633,
            "unit": "iter/sec",
            "range": "stddev: 0.00000228318058057084",
            "extra": "mean: 925.5168330325715 nsec\nrounds: 173914"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 5943888.755472845,
            "unit": "iter/sec",
            "range": "stddev: 8.591329312355631e-7",
            "extra": "mean: 168.24002620830603 nsec\nrounds: 91955"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 144263.93714733367,
            "unit": "iter/sec",
            "range": "stddev: 0.0000315946534286944",
            "extra": "mean: 6.931739281305774 usec\nrounds: 112677"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 207.50525621467904,
            "unit": "iter/sec",
            "range": "stddev: 0.001715639001055777",
            "extra": "mean: 4.819155033670224 msec\nrounds: 297"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 750.5898698129085,
            "unit": "iter/sec",
            "range": "stddev: 0.00045259792155847255",
            "extra": "mean: 1.3322855000018308 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8190.674949443976,
            "unit": "iter/sec",
            "range": "stddev: 0.00009532085252391979",
            "extra": "mean: 122.09006048614896 usec\nrounds: 11391"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 580601.2759887617,
            "unit": "iter/sec",
            "range": "stddev: 0.000011942247019366008",
            "extra": "mean: 1.7223523980325839 usec\nrounds: 93389"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 201043.10184513297,
            "unit": "iter/sec",
            "range": "stddev: 0.000009144835365300263",
            "extra": "mean: 4.974057755885191 usec\nrounds: 166667"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 156646.0527542627,
            "unit": "iter/sec",
            "range": "stddev: 0.00006887318127166045",
            "extra": "mean: 6.383818694549185 usec\nrounds: 144593"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 139224.15814457298,
            "unit": "iter/sec",
            "range": "stddev: 0.000056427651569942945",
            "extra": "mean: 7.182661495870431 usec\nrounds: 118808"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "c63964291afe32fd86f743935382f6f9ca47b11a",
          "message": "Merge pull request #3 from viestyle-dev/feature/proxy\n\nGraphProxyNode: Enhance graph subscription handling and edge connecti…",
          "timestamp": "2026-12-03T12:15:41+09:00",
          "tree_id": "e5e7cc509bc3625337df87f6eb02477f86ecf762",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/c63964291afe32fd86f743935382f6f9ca47b11a"
        },
        "date": 1796267864438,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 94151.00955359633,
            "unit": "iter/sec",
            "range": "stddev: 0.000004134702681603123",
            "extra": "mean: 10.621235021709891 usec\nrounds: 122444"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 98583.42122859297,
            "unit": "iter/sec",
            "range": "stddev: 0.000011687879039692157",
            "extra": "mean: 10.143693407446502 usec\nrounds: 131148"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 4870.262041553079,
            "unit": "iter/sec",
            "range": "stddev: 0.000033267503873540336",
            "extra": "mean: 205.32776090239074 usec\nrounds: 5274"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 944015.9817740249,
            "unit": "iter/sec",
            "range": "stddev: 4.2028113729294126e-7",
            "extra": "mean: 1.0593041000436636 usec\nrounds: 111633"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 113762.51743941884,
            "unit": "iter/sec",
            "range": "stddev: 0.000004204804995350418",
            "extra": "mean: 8.790241482942948 usec\nrounds: 131148"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 211.85807504122877,
            "unit": "iter/sec",
            "range": "stddev: 0.0002728762535902086",
            "extra": "mean: 4.720141065217336 msec\nrounds: 230"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1651729.4740637,
            "unit": "iter/sec",
            "range": "stddev: 1.41930741255485e-7",
            "extra": "mean: 605.4260190317236 nsec\nrounds: 180441"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 328698.0737143857,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011679869922146554",
            "extra": "mean: 3.0423056292959174 usec\nrounds: 195122"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1569213.5352035717,
            "unit": "iter/sec",
            "range": "stddev: 2.0048806461779868e-7",
            "extra": "mean: 637.2619006692328 nsec\nrounds: 179116"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 8837226.125079026,
            "unit": "iter/sec",
            "range": "stddev: 4.168082052985488e-8",
            "extra": "mean: 113.1576793268282 nsec\nrounds: 91258"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 184178.22079107005,
            "unit": "iter/sec",
            "range": "stddev: 0.00003974266905182041",
            "extra": "mean: 5.42952361959447 usec\nrounds: 120599"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 276.3161787886536,
            "unit": "iter/sec",
            "range": "stddev: 0.0007975703365238014",
            "extra": "mean: 3.6190425199997853 msec\nrounds: 300"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 855.9225561261865,
            "unit": "iter/sec",
            "range": "stddev: 0.00018214956340611795",
            "extra": "mean: 1.1683300000012764 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 10295.533606264022,
            "unit": "iter/sec",
            "range": "stddev: 0.00006759040888676845",
            "extra": "mean: 97.12949694919928 usec\nrounds: 12128"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 852613.1489867566,
            "unit": "iter/sec",
            "range": "stddev: 4.360299140535872e-7",
            "extra": "mean: 1.1728648580992012 usec\nrounds: 92670"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 273820.86268307397,
            "unit": "iter/sec",
            "range": "stddev: 0.000010605790440941656",
            "extra": "mean: 3.6520226771669373 usec\nrounds: 177778"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 260566.27356496322,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014183225118590245",
            "extra": "mean: 3.8377952231438135 usec\nrounds: 144572"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 220894.30202499594,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015058979662985968",
            "extra": "mean: 4.527052037253736 usec\nrounds: 125660"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "daee9e62cbc2bd1b5c1828018ecb17c0e4f704b6",
          "message": "Type the core without blanket suppressions (C1: settings, suppressions, _testing) (#4)\n\n- pyproject.toml: [tool.pyright] standard, Python 3.11; `# type: ignore`\n  no longer counts and an unneeded suppression is an error.\n- Remove 25 `# type: ignore` lines in data_type.py, port.py and nodes/.\n  Three stay as `# pyright: ignore[rule]` with the reason on the line\n  (port.py: _pending == 0 fills every slot; fft_nodes.py x2: numpy's\n  strides type).\n- ComposeNode: build the list of received values without None slots.\n- PackbitsNode: check bitorder before use (was a str typed as BitOrder).\n- _testing: test the dispatched value with isinstance(np.ndarray) instead\n  of hasattr(value, \"ndim\").\n- docs/building-dataflow-applications.md: the output example uses\n  PortValue.tolist() without hasattr; the dynamic port example uses\n  add_node_input_port and notify_node_updated instead of _persist.\n\npyright 1.1.414 (these settings): 29 -> 23, no new diagnostic.",
          "timestamp": "2026-12-16T11:24:29+09:00",
          "tree_id": "39d6391a31428a3f77201b4f1d669a1c0f1e8a0d",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/daee9e62cbc2bd1b5c1828018ecb17c0e4f704b6"
        },
        "date": 1797388014630,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 66411.9186767596,
            "unit": "iter/sec",
            "range": "stddev: 0.00004405105089772348",
            "extra": "mean: 15.05753816370228 usec\nrounds: 123717"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 53486.24513849206,
            "unit": "iter/sec",
            "range": "stddev: 0.00011222129289692695",
            "extra": "mean: 18.696395632385443 usec\nrounds: 128354"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3174.4280072452484,
            "unit": "iter/sec",
            "range": "stddev: 0.00020358893114109304",
            "extra": "mean: 315.01738194018606 usec\nrounds: 4917"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 662272.5574189195,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027305089794053586",
            "extra": "mean: 1.5099523433332538 usec\nrounds: 101266"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 96089.4960970978,
            "unit": "iter/sec",
            "range": "stddev: 0.000008818931275161578",
            "extra": "mean: 10.406964763240163 usec\nrounds: 121833"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 165.03507541837502,
            "unit": "iter/sec",
            "range": "stddev: 0.0026765263260983448",
            "extra": "mean: 6.059317981131785 msec\nrounds: 212"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1411222.1867673695,
            "unit": "iter/sec",
            "range": "stddev: 3.770912146813875e-7",
            "extra": "mean: 708.6056394074031 nsec\nrounds: 170213"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 295229.1256575547,
            "unit": "iter/sec",
            "range": "stddev: 0.000004184821745663438",
            "extra": "mean: 3.387199680155984 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1417536.3549052794,
            "unit": "iter/sec",
            "range": "stddev: 0.000003180328813013766",
            "extra": "mean: 705.4492793358395 nsec\nrounds: 171439"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 7713968.111434634,
            "unit": "iter/sec",
            "range": "stddev: 7.343365440758149e-8",
            "extra": "mean: 129.6349667971638 nsec\nrounds: 91258"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 130472.07093618937,
            "unit": "iter/sec",
            "range": "stddev: 0.00007981691863283344",
            "extra": "mean: 7.66447556802463 usec\nrounds: 109590"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 214.58351016387437,
            "unit": "iter/sec",
            "range": "stddev: 0.0019486998127896935",
            "extra": "mean: 4.6601903344591316 msec\nrounds: 296"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 604.89404040846,
            "unit": "iter/sec",
            "range": "stddev: 0.0017017369929643407",
            "extra": "mean: 1.6531821000000946 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 7972.257772959485,
            "unit": "iter/sec",
            "range": "stddev: 0.00011805929338391195",
            "extra": "mean: 125.43498071422457 usec\nrounds: 11511"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 675013.6540490843,
            "unit": "iter/sec",
            "range": "stddev: 0.000001291667556855363",
            "extra": "mean: 1.4814515143530629 usec\nrounds: 94859"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 191054.34760075176,
            "unit": "iter/sec",
            "range": "stddev: 0.000008534774664840903",
            "extra": "mean: 5.234112767167749 usec\nrounds: 176492"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 187549.97630868678,
            "unit": "iter/sec",
            "range": "stddev: 0.0000054503410065353714",
            "extra": "mean: 5.331912163796328 usec\nrounds: 144593"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 158659.2386091273,
            "unit": "iter/sec",
            "range": "stddev: 0.000007983825199753408",
            "extra": "mean: 6.302816077818189 usec\nrounds: 118822"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "67a90402fedbd37a29cad6f658b254a79a141400",
          "message": "Type the inspection state and refuse a slice that cannot index (C3) (#5)\n\n- probe.py: Taker (Protocol) says what a probe takes a dispatch for. The probe\n  applies the taker's own reduce to the dispatch and leaves\n  (result, count, time) or Failed in held. No state number beside nullable\n  values, no ClassVar marker to tell a watch from an activity entry.\n- hub.py: LatestWatch and ActivityEntry hold asked and held; the head\n  description says so.\n- probe.py: Accumulator.rings starts as an empty list; after a failed push the\n  counts are cleared too.\n- reduce.py: ReduceSpec.from_op refuses a slice that cannot index a value\n  (a step of 0, anything but null or up to three integers or nulls), so it\n  never becomes a watch and the other watches of the port go on.\n  Reduced.values is a list (empty when too large); batch is a Literal.\n- tests: the refusal, and that the other watches of the port go on.\n\npyright 1.1.414 (standard, type-ignore comments off): 29 to 19, nothing new.",
          "timestamp": "2026-12-16T11:35:56+09:00",
          "tree_id": "7b58b135e05b21ccbd5449c56c453c0bf3456439",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/67a90402fedbd37a29cad6f658b254a79a141400"
        },
        "date": 1797388718169,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 51189.31776397915,
            "unit": "iter/sec",
            "range": "stddev: 0.00003489355149360988",
            "extra": "mean: 19.53532580001836 usec\nrounds: 123717"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 48060.869806762814,
            "unit": "iter/sec",
            "range": "stddev: 0.00009833684496570712",
            "extra": "mean: 20.806947606663716 usec\nrounds: 128337"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 2366.053240650488,
            "unit": "iter/sec",
            "range": "stddev: 0.00026051885201330827",
            "extra": "mean: 422.6447582916919 usec\nrounds: 4824"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 498704.1316014765,
            "unit": "iter/sec",
            "range": "stddev: 0.000003866585492652557",
            "extra": "mean: 2.0051969427016307 usec\nrounds: 101266"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 65132.717456398226,
            "unit": "iter/sec",
            "range": "stddev: 0.000032800846024843814",
            "extra": "mean: 15.35326697630004 usec\nrounds: 121213"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 102.02196235557297,
            "unit": "iter/sec",
            "range": "stddev: 0.004715870156571625",
            "extra": "mean: 9.801811070000213 msec\nrounds: 200"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1035484.989601394,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021979203226627995",
            "extra": "mean: 965.7310439476338 nsec\nrounds: 172652"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 230651.92118626865,
            "unit": "iter/sec",
            "range": "stddev: 0.000005519429282780116",
            "extra": "mean: 4.335537266964385 usec\nrounds: 187512"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 932220.2457194173,
            "unit": "iter/sec",
            "range": "stddev: 0.000001679409050295097",
            "extra": "mean: 1.0727078762682638 usec\nrounds: 171439"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 5047061.21261448,
            "unit": "iter/sec",
            "range": "stddev: 3.3107984448834063e-7",
            "extra": "mean: 198.13510434560834 nsec\nrounds: 90229"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 98928.63162103799,
            "unit": "iter/sec",
            "range": "stddev: 0.00006169509677987524",
            "extra": "mean: 10.108297098767732 usec\nrounds: 110608"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 173.71166923836446,
            "unit": "iter/sec",
            "range": "stddev: 0.0022341603864346722",
            "extra": "mean: 5.756665653979846 msec\nrounds: 289"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 521.8067366227735,
            "unit": "iter/sec",
            "range": "stddev: 0.000876559852819287",
            "extra": "mean: 1.916418340001087 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 6352.412732267854,
            "unit": "iter/sec",
            "range": "stddev: 0.00013020572120631363",
            "extra": "mean: 157.42050180719178 usec\nrounds: 11343"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 502374.3458754226,
            "unit": "iter/sec",
            "range": "stddev: 0.000003304710738026558",
            "extra": "mean: 1.9905475034905993 usec\nrounds: 94492"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 144176.2535893204,
            "unit": "iter/sec",
            "range": "stddev: 0.00003583239200387562",
            "extra": "mean: 6.935954951697213 usec\nrounds: 167842"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 119689.00945271723,
            "unit": "iter/sec",
            "range": "stddev: 0.0002139925665356179",
            "extra": "mean: 8.354986013941797 usec\nrounds: 147254"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 147853.95885001466,
            "unit": "iter/sec",
            "range": "stddev: 0.000014271375788404124",
            "extra": "mean: 6.763430670222468 usec\nrounds: 118232"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "290e7be92b7e3f35d79375fc86d014c3940446f4",
          "message": "Merge pull request #8 from viestyle-dev/desk/c2\n\nType the edge records, the property declarations and the graph-referrer check (C2)",
          "timestamp": "2026-12-20T10:43:42+09:00",
          "tree_id": "cea4dcbe2f076a25ee26968daf5e52c2aac58dbf",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/290e7be92b7e3f35d79375fc86d014c3940446f4"
        },
        "date": 1797731184084,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 52846.84151605139,
            "unit": "iter/sec",
            "range": "stddev: 0.000020355395991760254",
            "extra": "mean: 18.922606750230585 usec\nrounds: 123077"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 67440.49640149533,
            "unit": "iter/sec",
            "range": "stddev: 0.000013774095477714785",
            "extra": "mean: 14.827886112324455 usec\nrounds: 128337"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 2938.543132130298,
            "unit": "iter/sec",
            "range": "stddev: 0.00016143541881247608",
            "extra": "mean: 340.30468672244723 usec\nrounds: 4903"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 691305.9465189598,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016540891143262352",
            "extra": "mean: 1.4465375352772065 usec\nrounds: 101699"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 50012.93279492906,
            "unit": "iter/sec",
            "range": "stddev: 0.00010793983948264944",
            "extra": "mean: 19.994828219739844 usec\nrounds: 121213"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 90.08649738375784,
            "unit": "iter/sec",
            "range": "stddev: 0.0050124414041904895",
            "extra": "mean: 11.10044267500065 msec\nrounds: 200"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 905189.0879029408,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028254757125883456",
            "extra": "mean: 1.1047415544046206 usec\nrounds: 170213"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 252824.3134764362,
            "unit": "iter/sec",
            "range": "stddev: 0.000004734243502616336",
            "extra": "mean: 3.9553157932067413 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1052047.986308823,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032236661591767",
            "extra": "mean: 950.5269845231632 nsec\nrounds: 171439"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6125589.4740607785,
            "unit": "iter/sec",
            "range": "stddev: 1.4248866349265937e-7",
            "extra": "mean: 163.2495948732067 nsec\nrounds: 91601"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 140687.72261004554,
            "unit": "iter/sec",
            "range": "stddev: 0.000011540695233950657",
            "extra": "mean: 7.107940774418342 usec\nrounds: 110096"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 178.939457231643,
            "unit": "iter/sec",
            "range": "stddev: 0.0024573299839294625",
            "extra": "mean: 5.588482358619582 msec\nrounds: 290"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 501.5916078547058,
            "unit": "iter/sec",
            "range": "stddev: 0.0007624165395167846",
            "extra": "mean: 1.993653770000208 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 5966.221551160034,
            "unit": "iter/sec",
            "range": "stddev: 0.00028090584683514825",
            "extra": "mean: 167.61026915025747 usec\nrounds: 11462"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 520116.45098518406,
            "unit": "iter/sec",
            "range": "stddev: 0.000006329449448244463",
            "extra": "mean: 1.9226463575722117 usec\nrounds: 93756"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 141466.49759547383,
            "unit": "iter/sec",
            "range": "stddev: 0.000032008628557810885",
            "extra": "mean: 7.068811464178037 usec\nrounds: 169005"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 146076.83990462386,
            "unit": "iter/sec",
            "range": "stddev: 0.00001975763225208924",
            "extra": "mean: 6.845712165274917 usec\nrounds: 145455"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 136507.70493886137,
            "unit": "iter/sec",
            "range": "stddev: 0.00005899836326381656",
            "extra": "mean: 7.325593822325829 usec\nrounds: 117083"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "fivetwothreesix@gmail.com",
            "name": "IOE",
            "username": "ContentsViewer"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "7763cd3bff731cc815782334ee6f3b137884af0d",
          "message": "Merge pull request #10 from viestyle-dev/fix/unwire-resets-port\n\nFix/unwire resets port",
          "timestamp": "2026-12-28T18:52:53+09:00",
          "tree_id": "e6b20c5b6b75489b51b919fd101541830d3f81f4",
          "url": "https://github.com/viestyle-dev/nonoha-core/commit/7763cd3bff731cc815782334ee6f3b137884af0d"
        },
        "date": 1798451729152,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 58630.089108918764,
            "unit": "iter/sec",
            "range": "stddev: 0.000040810999799756586",
            "extra": "mean: 17.056088694360874 usec\nrounds: 123717"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 80803.63165342638,
            "unit": "iter/sec",
            "range": "stddev: 0.000010351974383250132",
            "extra": "mean: 12.375681383840329 usec\nrounds: 129033"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3795.1386598462486,
            "unit": "iter/sec",
            "range": "stddev: 0.00009253113494840003",
            "extra": "mean: 263.49498388038154 usec\nrounds: 5149"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 809285.6162205206,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015852995215954838",
            "extra": "mean: 1.235657696068001 usec\nrounds: 104352"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 72883.81932463618,
            "unit": "iter/sec",
            "range": "stddev: 0.00014138209658792875",
            "extra": "mean: 13.720466480301207 usec\nrounds: 126985"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 139.2743178468693,
            "unit": "iter/sec",
            "range": "stddev: 0.0035966372123525945",
            "extra": "mean: 7.1800746574073315 msec\nrounds: 216"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1350412.1568364184,
            "unit": "iter/sec",
            "range": "stddev: 8.745125867437651e-7",
            "extra": "mean: 740.5146606076314 nsec\nrounds: 171439"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 298216.39744479867,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034613570355873925",
            "extra": "mean: 3.3532696678260456 usec\nrounds: 183218"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1338348.2338967803,
            "unit": "iter/sec",
            "range": "stddev: 9.497970762839796e-7",
            "extra": "mean: 747.1896885076732 nsec\nrounds: 172652"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 7025426.503430619,
            "unit": "iter/sec",
            "range": "stddev: 1.3422507552770685e-7",
            "extra": "mean: 142.34011266245005 nsec\nrounds: 91601"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 173483.7848227951,
            "unit": "iter/sec",
            "range": "stddev: 0.00001044450955190767",
            "extra": "mean: 5.7642274810954195 usec\nrounds: 110596"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 204.39830149747837,
            "unit": "iter/sec",
            "range": "stddev: 0.0017211129694786284",
            "extra": "mean: 4.892408560510161 msec\nrounds: 314"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 662.0899697510022,
            "unit": "iter/sec",
            "range": "stddev: 0.0009125218940372481",
            "extra": "mean: 1.5103687499994578 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8817.34775758774,
            "unit": "iter/sec",
            "range": "stddev: 0.00006989159139168184",
            "extra": "mean: 113.41278891256765 usec\nrounds: 11725"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 586124.7339835681,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024458353714222887",
            "extra": "mean: 1.706121482373722 usec\nrounds: 96386"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 234582.98382418463,
            "unit": "iter/sec",
            "range": "stddev: 0.000009241311211290484",
            "extra": "mean: 4.262883793606617 usec\nrounds: 176492"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 190210.34776611786,
            "unit": "iter/sec",
            "range": "stddev: 0.0000064003307028503755",
            "extra": "mean: 5.25733753049859 usec\nrounds: 145455"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 152375.5940803933,
            "unit": "iter/sec",
            "range": "stddev: 0.000058167622546166894",
            "extra": "mean: 6.562730770863479 usec\nrounds: 118232"
          }
        ]
      }
    ]
  }
}