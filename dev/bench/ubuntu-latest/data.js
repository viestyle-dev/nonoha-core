window.BENCHMARK_DATA = {
  "lastUpdate": 1798451646258,
  "repoUrl": "https://github.com/viestyle-dev/nonoha-core",
  "entries": {
    "nonoha-core Benchmark (ubuntu-latest)": [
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
        "date": 1793154991998,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 39300.27286478183,
            "unit": "iter/sec",
            "range": "stddev: 0.00000549994438341736",
            "extra": "mean: 25.445115952264302 usec\nrounds: 40922"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 39591.589438799725,
            "unit": "iter/sec",
            "range": "stddev: 0.00000145293053960405",
            "extra": "mean: 25.257889722911724 usec\nrounds: 41432"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 6606.80561867628,
            "unit": "iter/sec",
            "range": "stddev: 0.000004688517092432933",
            "extra": "mean: 151.35907694532068 usec\nrounds: 6849"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 892437.4471915637,
            "unit": "iter/sec",
            "range": "stddev: 8.609049424750443e-8",
            "extra": "mean: 1.1205267138295398 usec\nrounds: 92877"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 129336.59670590803,
            "unit": "iter/sec",
            "range": "stddev: 6.776849882635375e-7",
            "extra": "mean: 7.731763672998522 usec\nrounds: 134572"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 267.93521664203115,
            "unit": "iter/sec",
            "range": "stddev: 0.000060191544764280134",
            "extra": "mean: 3.732245475353199 msec\nrounds: 284"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1893510.1858690323,
            "unit": "iter/sec",
            "range": "stddev: 1.1006722239724409e-7",
            "extra": "mean: 528.1196834655375 nsec\nrounds: 195428"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 494814.1676050232,
            "unit": "iter/sec",
            "range": "stddev: 1.3851376317922357e-7",
            "extra": "mean: 2.0209607272163774 usec\nrounds: 51099"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1856647.8833711653,
            "unit": "iter/sec",
            "range": "stddev: 6.2555161261566e-8",
            "extra": "mean: 538.6050898268129 nsec\nrounds: 196156"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 11473967.030309191,
            "unit": "iter/sec",
            "range": "stddev: 7.410438095854673e-9",
            "extra": "mean: 87.15381501081468 nsec\nrounds: 119575"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 243519.57722064113,
            "unit": "iter/sec",
            "range": "stddev: 4.652685618588443e-7",
            "extra": "mean: 4.106446025462459 usec\nrounds: 131562"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 508.13736991466766,
            "unit": "iter/sec",
            "range": "stddev: 0.0000505378134775255",
            "extra": "mean: 1.9679717714285245 msec\nrounds: 525"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1174.845431464311,
            "unit": "iter/sec",
            "range": "stddev: 0.00004655304385845203",
            "extra": "mean: 851.1757999974634 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 14573.578903015825,
            "unit": "iter/sec",
            "range": "stddev: 0.00000317130394365741",
            "extra": "mean: 68.61732499990529 usec\nrounds: 15440"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 648294.1039594203,
            "unit": "iter/sec",
            "range": "stddev: 3.4944112709551646e-7",
            "extra": "mean: 1.5425097866732749 usec\nrounds: 68297"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 191823.93893870682,
            "unit": "iter/sec",
            "range": "stddev: 5.330190500492447e-7",
            "extra": "mean: 5.213113678786089 usec\nrounds: 103467"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 172487.74513297834,
            "unit": "iter/sec",
            "range": "stddev: 0.000002815253968829949",
            "extra": "mean: 5.7975133203176625 usec\nrounds: 184230"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 237712.97872734122,
            "unit": "iter/sec",
            "range": "stddev: 9.965789458786242e-7",
            "extra": "mean: 4.206753898561881 usec\nrounds: 126072"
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
        "date": 1793750936377,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 26319.001989136425,
            "unit": "iter/sec",
            "range": "stddev: 0.000004059319233306739",
            "extra": "mean: 37.99536169391094 usec\nrounds: 28502"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26927.193284124496,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031239786488683347",
            "extra": "mean: 37.13717911289222 usec\nrounds: 29032"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 2949.443983212774,
            "unit": "iter/sec",
            "range": "stddev: 0.00001554396745537822",
            "extra": "mean: 339.04695450792 usec\nrounds: 3605"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 492782.2060421965,
            "unit": "iter/sec",
            "range": "stddev: 2.1112089487403264e-7",
            "extra": "mean: 2.029294052704424 usec\nrounds: 51267"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 68871.17469901146,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026861383260251085",
            "extra": "mean: 14.519862691036014 usec\nrounds: 72224"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 100.09059821967085,
            "unit": "iter/sec",
            "range": "stddev: 0.00027664453926244946",
            "extra": "mean: 9.990948378640716 msec\nrounds: 103"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1086026.6181788386,
            "unit": "iter/sec",
            "range": "stddev: 1.1821348782129747e-7",
            "extra": "mean: 920.7877442975795 nsec\nrounds: 113033"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 270444.91942471784,
            "unit": "iter/sec",
            "range": "stddev: 5.034019992318949e-7",
            "extra": "mean: 3.6976105971122304 usec\nrounds: 143001"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1090470.4149338722,
            "unit": "iter/sec",
            "range": "stddev: 1.1639220318901828e-7",
            "extra": "mean: 917.0354246251213 nsec\nrounds: 113805"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6348776.841800167,
            "unit": "iter/sec",
            "range": "stddev: 1.4685927201484978e-8",
            "extra": "mean: 157.51065518884715 nsec\nrounds: 66103"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 134859.82426021542,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011170451178615468",
            "extra": "mean: 7.415106800602637 usec\nrounds: 141563"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 250.30047790172415,
            "unit": "iter/sec",
            "range": "stddev: 0.00008224761148368033",
            "extra": "mean: 3.995198125001709 msec\nrounds: 256"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 817.0949266800927,
            "unit": "iter/sec",
            "range": "stddev: 0.00005120256047203074",
            "extra": "mean: 1.2238480100018023 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8161.974028440889,
            "unit": "iter/sec",
            "range": "stddev: 0.000005600504094448389",
            "extra": "mean: 122.51938030131436 usec\nrounds: 8559"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 361438.4684711895,
            "unit": "iter/sec",
            "range": "stddev: 5.193575017974438e-7",
            "extra": "mean: 2.766722657468627 usec\nrounds: 189394"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 113559.41562321201,
            "unit": "iter/sec",
            "range": "stddev: 0.000001767287032492971",
            "extra": "mean: 8.805962891866061 usec\nrounds: 120701"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 98035.12301217626,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016153161194957651",
            "extra": "mean: 10.200425819589139 usec\nrounds: 102271"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 133411.4917564342,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014772796256170943",
            "extra": "mean: 7.495606164315089 usec\nrounds: 139025"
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
        "date": 1795012864507,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 30530.894812210918,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020007008101756445",
            "extra": "mean: 32.753707552654085 usec\nrounds: 34266"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 31000.456664883142,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020814999370847245",
            "extra": "mean: 32.25758932554001 usec\nrounds: 34044"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 4437.866885102828,
            "unit": "iter/sec",
            "range": "stddev: 0.000005952284980144611",
            "extra": "mean: 225.3334824793487 usec\nrounds: 4566"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 653991.4681590393,
            "unit": "iter/sec",
            "range": "stddev: 1.7776344108328183e-7",
            "extra": "mean: 1.5290719354718354 usec\nrounds: 69440"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 97756.72503673371,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010711697216731612",
            "extra": "mean: 10.229475257321 usec\nrounds: 102313"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 187.39940527473837,
            "unit": "iter/sec",
            "range": "stddev: 0.00007612751521205756",
            "extra": "mean: 5.336196230366592 msec\nrounds: 191"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1442133.1095170327,
            "unit": "iter/sec",
            "range": "stddev: 7.343767575119581e-8",
            "extra": "mean: 693.4172673803549 nsec\nrounds: 150376"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 323387.20706528466,
            "unit": "iter/sec",
            "range": "stddev: 3.899293117620044e-7",
            "extra": "mean: 3.0922682720659456 usec\nrounds: 166169"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1408416.3717749184,
            "unit": "iter/sec",
            "range": "stddev: 8.409410541122879e-8",
            "extra": "mean: 710.0173074101383 nsec\nrounds: 149254"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 8084748.149321945,
            "unit": "iter/sec",
            "range": "stddev: 1.1149618307228708e-8",
            "extra": "mean: 123.68969095013931 nsec\nrounds: 83417"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 179464.1304907966,
            "unit": "iter/sec",
            "range": "stddev: 6.776362511999922e-7",
            "extra": "mean: 5.572144122979955 usec\nrounds: 192419"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 298.13543439491133,
            "unit": "iter/sec",
            "range": "stddev: 0.00035946662019161217",
            "extra": "mean: 3.354180297385906 msec\nrounds: 306"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 905.1149120770983,
            "unit": "iter/sec",
            "range": "stddev: 0.00008743322463990756",
            "extra": "mean: 1.104832089999661 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 10518.729367004835,
            "unit": "iter/sec",
            "range": "stddev: 0.000004181641188992556",
            "extra": "mean: 95.06851684356491 usec\nrounds: 10657"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 619229.959284773,
            "unit": "iter/sec",
            "range": "stddev: 1.3737948425369263e-7",
            "extra": "mean: 1.6149089445785423 usec\nrounds: 65604"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 171922.5681750873,
            "unit": "iter/sec",
            "range": "stddev: 7.084202609827874e-7",
            "extra": "mean: 5.816572022013958 usec\nrounds: 179598"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 196402.97978061595,
            "unit": "iter/sec",
            "range": "stddev: 5.690130896873467e-7",
            "extra": "mean: 5.0915724451686515 usec\nrounds: 104341"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 214723.9707621169,
            "unit": "iter/sec",
            "range": "stddev: 4.94491564335867e-7",
            "extra": "mean: 4.657141894548213 usec\nrounds: 112196"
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
        "date": 1795062579461,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 37344.50937255047,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014734301235647118",
            "extra": "mean: 26.777698162371234 usec\nrounds: 37984"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 37780.063046639465,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013587066380279571",
            "extra": "mean: 26.4689870624488 usec\nrounds: 38338"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 4700.00882640795,
            "unit": "iter/sec",
            "range": "stddev: 0.000010398690345854044",
            "extra": "mean: 212.76555788178473 usec\nrounds: 4872"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 788583.4711512295,
            "unit": "iter/sec",
            "range": "stddev: 1.4590808707994594e-7",
            "extra": "mean: 1.2680965764348682 usec\nrounds: 87920"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 108516.4397950929,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011385389054468897",
            "extra": "mean: 9.21519358622766 usec\nrounds: 121863"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 218.86865253535288,
            "unit": "iter/sec",
            "range": "stddev: 0.00004145073576475583",
            "extra": "mean: 4.568950319820123 msec\nrounds: 222"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1572302.1398524274,
            "unit": "iter/sec",
            "range": "stddev: 8.25959572925319e-8",
            "extra": "mean: 636.0100737978149 nsec\nrounds: 168834"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 423064.8340721492,
            "unit": "iter/sec",
            "range": "stddev: 1.668660220065094e-7",
            "extra": "mean: 2.363703904138407 usec\nrounds: 42519"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1585458.7925927879,
            "unit": "iter/sec",
            "range": "stddev: 8.196832938986474e-8",
            "extra": "mean: 630.732255339571 nsec\nrounds: 170533"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 10196881.33824133,
            "unit": "iter/sec",
            "range": "stddev: 9.463481617339588e-9",
            "extra": "mean: 98.06920045737363 nsec\nrounds: 108437"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 195406.06353950297,
            "unit": "iter/sec",
            "range": "stddev: 5.547886197173166e-7",
            "extra": "mean: 5.117548462347698 usec\nrounds: 109518"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 363.43016604573313,
            "unit": "iter/sec",
            "range": "stddev: 0.00003262479320625914",
            "extra": "mean: 2.751560254010842 msec\nrounds: 374"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1195.627551782735,
            "unit": "iter/sec",
            "range": "stddev: 0.000033848732090948124",
            "extra": "mean: 836.3808600002187 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 12714.506356472524,
            "unit": "iter/sec",
            "range": "stddev: 0.000003406604994038994",
            "extra": "mean: 78.65032050504531 usec\nrounds: 13148"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 858262.4138294839,
            "unit": "iter/sec",
            "range": "stddev: 1.2990371151320658e-7",
            "extra": "mean: 1.1651448133888336 usec\nrounds: 91100"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 202920.77412630024,
            "unit": "iter/sec",
            "range": "stddev: 5.626856641404382e-7",
            "extra": "mean: 4.928031663123798 usec\nrounds: 108249"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 256522.30754398083,
            "unit": "iter/sec",
            "range": "stddev: 0.000004562490761783689",
            "extra": "mean: 3.898296446707855 usec\nrounds: 142572"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 268170.0861914956,
            "unit": "iter/sec",
            "range": "stddev: 4.95796950885804e-7",
            "extra": "mean: 3.728976688644972 usec\nrounds: 144865"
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
        "date": 1795111077947,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 26065.54736835556,
            "unit": "iter/sec",
            "range": "stddev: 0.000003974665854317376",
            "extra": "mean: 38.36481873440467 usec\nrounds: 28461"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26680.56276673039,
            "unit": "iter/sec",
            "range": "stddev: 0.000003414860816291693",
            "extra": "mean: 37.48046878707373 usec\nrounds: 28674"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3287.142415387925,
            "unit": "iter/sec",
            "range": "stddev: 0.00003291506202106714",
            "extra": "mean: 304.2155993359926 usec\nrounds: 3614"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 503369.4771787104,
            "unit": "iter/sec",
            "range": "stddev: 2.029943049475168e-7",
            "extra": "mean: 1.9866123103146216 usec\nrounds: 52785"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 68123.07052518764,
            "unit": "iter/sec",
            "range": "stddev: 0.000002595352225776262",
            "extra": "mean: 14.679314838432932 usec\nrounds: 73660"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 101.4122645375702,
            "unit": "iter/sec",
            "range": "stddev: 0.00009163985618923477",
            "extra": "mean: 9.860740262135947 msec\nrounds: 103"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1065266.2796235643,
            "unit": "iter/sec",
            "range": "stddev: 1.4343274268589676e-7",
            "extra": "mean: 938.7324269324902 nsec\nrounds: 111025"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 267076.18664447,
            "unit": "iter/sec",
            "range": "stddev: 5.611754493112286e-7",
            "extra": "mean: 3.744249955654763 usec\nrounds: 140945"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1070536.801402272,
            "unit": "iter/sec",
            "range": "stddev: 1.1068956619434135e-7",
            "extra": "mean: 934.1108112215592 nsec\nrounds: 111782"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 5680782.337683692,
            "unit": "iter/sec",
            "range": "stddev: 1.3538939836508475e-8",
            "extra": "mean: 176.03209215855924 nsec\nrounds: 61047"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 131461.28770366352,
            "unit": "iter/sec",
            "range": "stddev: 9.593559193025563e-7",
            "extra": "mean: 7.606802104769984 usec\nrounds: 138447"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 262.86623251355866,
            "unit": "iter/sec",
            "range": "stddev: 0.000027674098546214344",
            "extra": "mean: 3.8042162754716697 msec\nrounds: 265"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 860.3965696853879,
            "unit": "iter/sec",
            "range": "stddev: 0.00004651209600409715",
            "extra": "mean: 1.162254749999363 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8220.34800470707,
            "unit": "iter/sec",
            "range": "stddev: 0.000004163134214013161",
            "extra": "mean: 121.6493510283735 usec\nrounds: 8703"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 457430.8806728776,
            "unit": "iter/sec",
            "range": "stddev: 1.791032702745102e-7",
            "extra": "mean: 2.1861226302192907 usec\nrounds: 47304"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 136231.53715711794,
            "unit": "iter/sec",
            "range": "stddev: 0.000001146755992384413",
            "extra": "mean: 7.340444223621175 usec\nrounds: 145922"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 141287.70183308783,
            "unit": "iter/sec",
            "range": "stddev: 0.000001233654529605202",
            "extra": "mean: 7.077756853751954 usec\nrounds: 151012"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 161179.54536887805,
            "unit": "iter/sec",
            "range": "stddev: 9.516031156401292e-7",
            "extra": "mean: 6.204261202694078 usec\nrounds: 172414"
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
        "date": 1795151695605,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 42099.891836408206,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012300866000325913",
            "extra": "mean: 23.753030147578546 usec\nrounds: 43851"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 42576.687864910506,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011665899068933834",
            "extra": "mean: 23.487031287470064 usec\nrounds: 44299"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 7176.552255323918,
            "unit": "iter/sec",
            "range": "stddev: 0.00000423944104522391",
            "extra": "mean: 139.34267659768673 usec\nrounds: 7384"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 970483.8098804404,
            "unit": "iter/sec",
            "range": "stddev: 8.209010606517788e-8",
            "extra": "mean: 1.0304138923483916 usec\nrounds: 98961"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 138756.0892141341,
            "unit": "iter/sec",
            "range": "stddev: 6.465602408823781e-7",
            "extra": "mean: 7.206890923948994 usec\nrounds: 143267"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 287.5438247346961,
            "unit": "iter/sec",
            "range": "stddev: 0.00006841864592809028",
            "extra": "mean: 3.4777307456442705 msec\nrounds: 287"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 2094559.4147393908,
            "unit": "iter/sec",
            "range": "stddev: 5.090295034186572e-8",
            "extra": "mean: 477.4273734911091 nsec\nrounds: 194251"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 530398.1613009888,
            "unit": "iter/sec",
            "range": "stddev: 1.0923140899134902e-7",
            "extra": "mean: 1.8853760683241438 usec\nrounds: 53799"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 2108198.9436167837,
            "unit": "iter/sec",
            "range": "stddev: 4.6534038414730165e-8",
            "extra": "mean: 474.33853575726005 nsec\nrounds: 194251"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 12280304.481341418,
            "unit": "iter/sec",
            "range": "stddev: 6.062799005348987e-9",
            "extra": "mean: 81.4312056772013 nsec\nrounds: 125755"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 287930.1358913226,
            "unit": "iter/sec",
            "range": "stddev: 3.3097820958711287e-7",
            "extra": "mean: 3.473064731152155 usec\nrounds: 150399"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 423.3473924145748,
            "unit": "iter/sec",
            "range": "stddev: 0.00006675149908390926",
            "extra": "mean: 2.3621262771844878 msec\nrounds: 469"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1277.995759122899,
            "unit": "iter/sec",
            "range": "stddev: 0.00005331829908349822",
            "extra": "mean: 782.4752100009391 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 14731.334771587919,
            "unit": "iter/sec",
            "range": "stddev: 0.000002808306019559417",
            "extra": "mean: 67.88251136133864 usec\nrounds: 15007"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 909882.9605802901,
            "unit": "iter/sec",
            "range": "stddev: 7.838008686242413e-8",
            "extra": "mean: 1.0990424519679012 usec\nrounds: 92799"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 252085.477408583,
            "unit": "iter/sec",
            "range": "stddev: 2.927394293159586e-7",
            "extra": "mean: 3.966908408528384 usec\nrounds: 130023"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 287471.7578957181,
            "unit": "iter/sec",
            "range": "stddev: 2.7783804349847354e-7",
            "extra": "mean: 3.4786025845459063 usec\nrounds: 147493"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 310160.6401630214,
            "unit": "iter/sec",
            "range": "stddev: 3.465430535857062e-7",
            "extra": "mean: 3.224135723586323 usec\nrounds: 163693"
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
        "date": 1795182220683,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 26423.343716269283,
            "unit": "iter/sec",
            "range": "stddev: 0.000003334596802650845",
            "extra": "mean: 37.84532384462318 usec\nrounds: 29298"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26878.739625423357,
            "unit": "iter/sec",
            "range": "stddev: 0.000003452583216725727",
            "extra": "mean: 37.20412541420455 usec\nrounds: 29574"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3539.396567404115,
            "unit": "iter/sec",
            "range": "stddev: 0.000012514120102850605",
            "extra": "mean: 282.53403679300783 usec\nrounds: 3642"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 481721.23995943664,
            "unit": "iter/sec",
            "range": "stddev: 2.2133446257065628e-7",
            "extra": "mean: 2.075889367228631 usec\nrounds: 50824"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 69373.39208502727,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023435624152131516",
            "extra": "mean: 14.414748507242564 usec\nrounds: 73020"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 101.93818591711839,
            "unit": "iter/sec",
            "range": "stddev: 0.0002290654057328744",
            "extra": "mean: 9.809866548077064 msec\nrounds: 104"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1040546.9237452013,
            "unit": "iter/sec",
            "range": "stddev: 1.103837836055347e-7",
            "extra": "mean: 961.0330655732075 nsec\nrounds: 110048"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 244741.215638685,
            "unit": "iter/sec",
            "range": "stddev: 4.509024118453128e-7",
            "extra": "mean: 4.085948488040177 usec\nrounds: 126359"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1056663.4460232048,
            "unit": "iter/sec",
            "range": "stddev: 1.366062646336057e-7",
            "extra": "mean: 946.375124230529 nsec\nrounds: 111285"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6105827.32052762,
            "unit": "iter/sec",
            "range": "stddev: 1.574880065156288e-8",
            "extra": "mean: 163.7779693896678 nsec\nrounds: 62267"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 122731.87101575901,
            "unit": "iter/sec",
            "range": "stddev: 0.000001038287161005491",
            "extra": "mean: 8.147842868553662 usec\nrounds: 133977"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 263.0004674680764,
            "unit": "iter/sec",
            "range": "stddev: 0.00026079727519342816",
            "extra": "mean: 3.802274610486699 msec\nrounds: 267"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 851.4686578433106,
            "unit": "iter/sec",
            "range": "stddev: 0.00012663676784683336",
            "extra": "mean: 1.174441349999782 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8433.530863939226,
            "unit": "iter/sec",
            "range": "stddev: 0.0000065866435643787955",
            "extra": "mean: 118.57429778029044 usec\nrounds: 8785"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 467041.3313224405,
            "unit": "iter/sec",
            "range": "stddev: 2.0123995312420508e-7",
            "extra": "mean: 2.1411381240467255 usec\nrounds: 48594"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 140638.17017229184,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011457145870144768",
            "extra": "mean: 7.110445185506385 usec\nrounds: 150535"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 150838.28546675725,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010307426918696503",
            "extra": "mean: 6.629616591739812 usec\nrounds: 159694"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 152380.03083497263,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010200320389660154",
            "extra": "mean: 6.56253968791356 usec\nrounds: 168351"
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
        "date": 1796267803240,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 33587.13563869142,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021014150528840947",
            "extra": "mean: 29.773304004168452 usec\nrounds: 34914"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 33806.68922547595,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023970547958198533",
            "extra": "mean: 29.579944765677407 usec\nrounds: 35286"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 4520.449497316425,
            "unit": "iter/sec",
            "range": "stddev: 0.0000074162026336816734",
            "extra": "mean: 221.21693884505342 usec\nrounds: 4693"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 677541.5338080594,
            "unit": "iter/sec",
            "range": "stddev: 1.5634535486303152e-7",
            "extra": "mean: 1.4759242793273275 usec\nrounds: 74306"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 99339.83491579082,
            "unit": "iter/sec",
            "range": "stddev: 0.000001316372301024723",
            "extra": "mean: 10.066455222597138 usec\nrounds: 111161"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 188.25506331240308,
            "unit": "iter/sec",
            "range": "stddev: 0.0003171041386999522",
            "extra": "mean: 5.311942119402828 msec\nrounds: 201"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1423462.88185311,
            "unit": "iter/sec",
            "range": "stddev: 9.14487562488499e-8",
            "extra": "mean: 702.512171373352 nsec\nrounds: 154584"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 381183.90664815,
            "unit": "iter/sec",
            "range": "stddev: 2.0290881886671938e-7",
            "extra": "mean: 2.62340561224963 usec\nrounds: 40572"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1425297.2130182465,
            "unit": "iter/sec",
            "range": "stddev: 1.1220262880978847e-7",
            "extra": "mean: 701.608051195427 nsec\nrounds: 156275"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 9210470.552888896,
            "unit": "iter/sec",
            "range": "stddev: 1.0507588829417995e-8",
            "extra": "mean: 108.5720858948218 nsec\nrounds: 98562"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 178769.76143727175,
            "unit": "iter/sec",
            "range": "stddev: 6.21058230107631e-7",
            "extra": "mean: 5.593787181681106 usec\nrounds: 100614"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 333.3686250644897,
            "unit": "iter/sec",
            "range": "stddev: 0.00007773069928391277",
            "extra": "mean: 2.9996824080447024 msec\nrounds: 348"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1082.7739777088948,
            "unit": "iter/sec",
            "range": "stddev: 0.000049147527961575516",
            "extra": "mean: 923.5537800012139 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 11234.643844444307,
            "unit": "iter/sec",
            "range": "stddev: 0.000008123919841977449",
            "extra": "mean: 89.01038732033454 usec\nrounds: 11830"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 740012.9448714433,
            "unit": "iter/sec",
            "range": "stddev: 2.6730822090675987e-7",
            "extra": "mean: 1.3513277124817533 usec\nrounds: 80065"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 176532.7719375181,
            "unit": "iter/sec",
            "range": "stddev: 8.316448462879198e-7",
            "extra": "mean: 5.664670582264122 usec\nrounds: 193499"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 223905.33840704578,
            "unit": "iter/sec",
            "range": "stddev: 6.211672068611848e-7",
            "extra": "mean: 4.466173102947921 usec\nrounds: 124891"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 210785.0380245571,
            "unit": "iter/sec",
            "range": "stddev: 6.395819085619396e-7",
            "extra": "mean: 4.744169744550355 usec\nrounds: 115447"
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
        "date": 1797387931617,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 26054.477318576177,
            "unit": "iter/sec",
            "range": "stddev: 0.000005221242713980594",
            "extra": "mean: 38.38111921312755 usec\nrounds: 27044"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26907.88687180681,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028145155196111122",
            "extra": "mean: 37.16382504371856 usec\nrounds: 29716"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 2931.3796709614776,
            "unit": "iter/sec",
            "range": "stddev: 0.000009937520695840194",
            "extra": "mean: 341.136294935144 usec\nrounds: 3021"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 477689.20034169446,
            "unit": "iter/sec",
            "range": "stddev: 1.6765860456407937e-7",
            "extra": "mean: 2.0934113630467315 usec\nrounds: 49881"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 67893.01118499842,
            "unit": "iter/sec",
            "range": "stddev: 0.000002099078801008434",
            "extra": "mean: 14.729056533891947 usec\nrounds: 71603"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 102.48741764900251,
            "unit": "iter/sec",
            "range": "stddev: 0.00014830422662139207",
            "extra": "mean: 9.757295314287127 msec\nrounds: 105"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1038002.1632437409,
            "unit": "iter/sec",
            "range": "stddev: 1.0184721846241667e-7",
            "extra": "mean: 963.389129050555 nsec\nrounds: 106872"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 242197.44240284196,
            "unit": "iter/sec",
            "range": "stddev: 4.861054720292872e-7",
            "extra": "mean: 4.128862757917654 usec\nrounds: 128634"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1041529.7230840098,
            "unit": "iter/sec",
            "range": "stddev: 9.939480787613372e-8",
            "extra": "mean: 960.1262237998704 nsec\nrounds: 106758"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6027058.569671381,
            "unit": "iter/sec",
            "range": "stddev: 1.3679099965969879e-8",
            "extra": "mean: 165.91841417177014 nsec\nrounds: 63172"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 128206.07690556289,
            "unit": "iter/sec",
            "range": "stddev: 8.670004232351629e-7",
            "extra": "mean: 7.7999422814926636 usec\nrounds: 137495"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 238.1137130354563,
            "unit": "iter/sec",
            "range": "stddev: 0.0003589632830458178",
            "extra": "mean: 4.199674127340558 msec\nrounds: 267"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 637.8363936389142,
            "unit": "iter/sec",
            "range": "stddev: 0.00007693843826026106",
            "extra": "mean: 1.5678001599985691 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 7675.709023118842,
            "unit": "iter/sec",
            "range": "stddev: 0.000009130195785118595",
            "extra": "mean: 130.2811241265206 usec\nrounds: 8443"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 465349.77000613144,
            "unit": "iter/sec",
            "range": "stddev: 1.8983353835914427e-7",
            "extra": "mean: 2.1489212296953317 usec\nrounds: 48126"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 140747.6953845248,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011011562012910301",
            "extra": "mean: 7.1049120716895935 usec\nrounds: 149656"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 144150.21832641467,
            "unit": "iter/sec",
            "range": "stddev: 0.000001075272774493513",
            "extra": "mean: 6.937207668569698 usec\nrounds: 151241"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 155083.9654569752,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011367710274184157",
            "extra": "mean: 6.448119875277688 usec\nrounds: 170911"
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
        "date": 1797388611093,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 39579.329992486506,
            "unit": "iter/sec",
            "range": "stddev: 0.000008494103997064387",
            "extra": "mean: 25.26571319397862 usec\nrounds: 42527"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 40950.89484450469,
            "unit": "iter/sec",
            "range": "stddev: 0.000001923476208922128",
            "extra": "mean: 24.41949080226735 usec\nrounds: 42891"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 6905.323794297697,
            "unit": "iter/sec",
            "range": "stddev: 0.000005099869825123585",
            "extra": "mean: 144.81580151618434 usec\nrounds: 7255"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 914322.3624249999,
            "unit": "iter/sec",
            "range": "stddev: 3.042398335876288e-7",
            "extra": "mean: 1.0937061599891658 usec\nrounds: 97419"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 131513.69593305283,
            "unit": "iter/sec",
            "range": "stddev: 9.178988007225004e-7",
            "extra": "mean: 7.603770792884194 usec\nrounds: 141623"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 278.103948213761,
            "unit": "iter/sec",
            "range": "stddev: 0.00012938550165242485",
            "extra": "mean: 3.5957777889271934 msec\nrounds: 289"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1954801.0697331238,
            "unit": "iter/sec",
            "range": "stddev: 6.285263301849586e-8",
            "extra": "mean: 511.561005098473 nsec\nrounds: 198926"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 478485.3650056584,
            "unit": "iter/sec",
            "range": "stddev: 9.335759215595252e-7",
            "extra": "mean: 2.0899280795938577 usec\nrounds: 52718"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1998749.1891445185,
            "unit": "iter/sec",
            "range": "stddev: 6.870049864879827e-8",
            "extra": "mean: 500.3128984022972 nsec\nrounds: 184230"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 11767461.27293372,
            "unit": "iter/sec",
            "range": "stddev: 3.363338091962673e-8",
            "extra": "mean: 84.98009696448852 nsec\nrounds: 122519"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 273262.6795648763,
            "unit": "iter/sec",
            "range": "stddev: 5.266957306589754e-7",
            "extra": "mean: 3.6594825227957495 usec\nrounds: 145561"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 529.1702151782155,
            "unit": "iter/sec",
            "range": "stddev: 0.0000394718269038652",
            "extra": "mean: 1.88975110714275 msec\nrounds: 448"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 1178.1669268379337,
            "unit": "iter/sec",
            "range": "stddev: 0.00003651705103387805",
            "extra": "mean: 848.7761599995736 usec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 13611.759699431337,
            "unit": "iter/sec",
            "range": "stddev: 0.000002655456270742858",
            "extra": "mean: 73.4658870037044 usec\nrounds: 14204"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 843111.0768691597,
            "unit": "iter/sec",
            "range": "stddev: 6.26016550387986e-7",
            "extra": "mean: 1.186083337575869 usec\nrounds: 90359"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 239924.74042429452,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013671174357219228",
            "extra": "mean: 4.16797366637368 usec\nrounds: 126872"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 258218.83554816214,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029623776051066742",
            "extra": "mean: 3.8726841823027405 usec\nrounds: 144509"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 299164.286217765,
            "unit": "iter/sec",
            "range": "stddev: 3.847568142919822e-7",
            "extra": "mean: 3.342644981600808 usec\nrounds: 161317"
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
        "date": 1797731088653,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 26517.496243127327,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025495644904525873",
            "extra": "mean: 37.710950944668284 usec\nrounds: 27153"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26958.03967227831,
            "unit": "iter/sec",
            "range": "stddev: 0.000003153377549157129",
            "extra": "mean: 37.09468537611536 usec\nrounds: 30074"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3533.7180169849007,
            "unit": "iter/sec",
            "range": "stddev: 0.000011879043373437172",
            "extra": "mean: 282.98805824162423 usec\nrounds: 3640"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 484202.23229380656,
            "unit": "iter/sec",
            "range": "stddev: 2.8208523858861753e-7",
            "extra": "mean: 2.0652527669331393 usec\nrounds: 51212"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 69369.73675138976,
            "unit": "iter/sec",
            "range": "stddev: 0.000002031798866684248",
            "extra": "mean: 14.415508070671262 usec\nrounds: 73228"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 100.9561633704885,
            "unit": "iter/sec",
            "range": "stddev: 0.0002036139062278301",
            "extra": "mean: 9.905289252427355 msec\nrounds: 103"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 980870.7039682699,
            "unit": "iter/sec",
            "range": "stddev: 1.0586117338841237e-7",
            "extra": "mean: 1.0195023624971284 usec\nrounds: 107090"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 249763.34333068907,
            "unit": "iter/sec",
            "range": "stddev: 5.07896956353232e-7",
            "extra": "mean: 4.00379009451355 usec\nrounds: 133441"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1022180.4110961327,
            "unit": "iter/sec",
            "range": "stddev: 1.1505714234315978e-7",
            "extra": "mean: 978.3008842124116 nsec\nrounds: 105631"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6060308.554604906,
            "unit": "iter/sec",
            "range": "stddev: 1.541616928416174e-8",
            "extra": "mean: 165.0080999984961 nsec\nrounds: 63821"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 127235.15520376341,
            "unit": "iter/sec",
            "range": "stddev: 9.098372516867852e-7",
            "extra": "mean: 7.8594630422584775 usec\nrounds: 132381"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 234.84191320990854,
            "unit": "iter/sec",
            "range": "stddev: 0.00006032654263545518",
            "extra": "mean: 4.258183670587672 msec\nrounds: 255"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 750.7479439006859,
            "unit": "iter/sec",
            "range": "stddev: 0.00007441789874030467",
            "extra": "mean: 1.3320049799993683 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 7544.158260361766,
            "unit": "iter/sec",
            "range": "stddev: 0.000005960482823706858",
            "extra": "mean: 132.55289264730334 usec\nrounds: 8337"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 472429.3422559931,
            "unit": "iter/sec",
            "range": "stddev: 1.7623328531290534e-7",
            "extra": "mean: 2.1167186509299984 usec\nrounds: 48641"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 142324.07745497845,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010512333575994634",
            "extra": "mean: 7.026218036202141 usec\nrounds: 148324"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 145858.27075928505,
            "unit": "iter/sec",
            "range": "stddev: 0.000001222313216927894",
            "extra": "mean: 6.85597048967031 usec\nrounds: 156962"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 165930.4389111171,
            "unit": "iter/sec",
            "range": "stddev: 8.796237929069779e-7",
            "extra": "mean: 6.026621797436838 usec\nrounds: 173883"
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
        "date": 1798451645419,
        "tool": "pytest",
        "benches": [
          {
            "name": "benchmarks/test_endian_conversion.py::test_frombuffer_big_to_native",
            "value": 25574.677080993835,
            "unit": "iter/sec",
            "range": "stddev: 0.000005360912574002515",
            "extra": "mean: 39.10117796729341 usec\nrounds: 28376"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_astype_native_to_big",
            "value": 26469.62936019335,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031418090143379784",
            "extra": "mean: 37.77914629601354 usec\nrounds: 28456"
          },
          {
            "name": "benchmarks/test_endian_conversion.py::test_total_cost_convert_once",
            "value": 3686.466750624615,
            "unit": "iter/sec",
            "range": "stddev: 0.00001816985250959048",
            "extra": "mean: 271.26244928984244 usec\nrounds: 4013"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_add_node",
            "value": 531912.4205953003,
            "unit": "iter/sec",
            "range": "stddev: 1.833570700077028e-7",
            "extra": "mean: 1.8800087406886432 usec\nrounds: 57055"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_fft_node",
            "value": 84029.14875098644,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014032910842890039",
            "extra": "mean: 11.900632278965707 usec\nrounds: 90449"
          },
          {
            "name": "benchmarks/test_node_compute.py::test_values_buffer_node",
            "value": 160.19061567584137,
            "unit": "iter/sec",
            "range": "stddev: 0.00016969725961930735",
            "extra": "mean: 6.242562935294416 msec\nrounds: 170"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_10_callbacks",
            "value": 1114012.081026522,
            "unit": "iter/sec",
            "range": "stddev: 1.5277075594047929e-7",
            "extra": "mean: 897.656333384361 nsec\nrounds: 120149"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_100_callbacks",
            "value": 269799.8965891642,
            "unit": "iter/sec",
            "range": "stddev: 5.113382568941846e-7",
            "extra": "mean: 3.7064506422800543 usec\nrounds: 143473"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_large_payload",
            "value": 1136583.5689505066,
            "unit": "iter/sec",
            "range": "stddev: 1.070567725129213e-7",
            "extra": "mean: 879.8297171614824 nsec\nrounds: 123427"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_receive_value_with_index",
            "value": 6803557.556337791,
            "unit": "iter/sec",
            "range": "stddev: 1.4619790237410208e-8",
            "extra": "mean: 146.98192698736264 nsec\nrounds: 69440"
          },
          {
            "name": "benchmarks/test_port_dispatch.py::test_dispatch_chain_10",
            "value": 141319.96012337602,
            "unit": "iter/sec",
            "range": "stddev: 8.666379206698038e-7",
            "extra": "mean: 7.076141255113388 usec\nrounds: 154536"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_1000",
            "value": 233.79279185084454,
            "unit": "iter/sec",
            "range": "stddev: 0.00014387044835836708",
            "extra": "mean: 4.277291836430875 msec\nrounds: 269"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_unsubscribe_middle",
            "value": 704.1099871624785,
            "unit": "iter/sec",
            "range": "stddev: 0.00007329373756258488",
            "extra": "mean: 1.4202326599995274 msec\nrounds: 100"
          },
          {
            "name": "benchmarks/test_port_subscribe.py::test_subscribe_unsubscribe_cycle",
            "value": 8621.16822903038,
            "unit": "iter/sec",
            "range": "stddev: 0.000007480573258105523",
            "extra": "mean: 115.99356066764396 usec\nrounds: 9107"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_small",
            "value": 532302.0511073357,
            "unit": "iter/sec",
            "range": "stddev: 1.6931531120794177e-7",
            "extra": "mean: 1.878632625817898 usec\nrounds: 55876"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_f32_large",
            "value": 143867.39086122115,
            "unit": "iter/sec",
            "range": "stddev: 9.925732173925807e-7",
            "extra": "mean: 6.950845455761621 usec\nrounds: 154823"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_multi_value",
            "value": 173705.07943036963,
            "unit": "iter/sec",
            "range": "stddev: 7.805588039579449e-7",
            "extra": "mean: 5.756884043226002 usec\nrounds: 187337"
          },
          {
            "name": "benchmarks/test_serialization.py::test_to_bytes_string",
            "value": 180555.32181162882,
            "unit": "iter/sec",
            "range": "stddev: 7.98875411021754e-7",
            "extra": "mean: 5.53846870846204 usec\nrounds: 195772"
          }
        ]
      }
    ]
  }
}