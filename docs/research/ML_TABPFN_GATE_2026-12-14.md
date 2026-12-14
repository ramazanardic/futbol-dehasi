# TabPFN v2 pilot license and comparison

Built with PriorLabs-TabPFN

Official [v2 classifier card](https://huggingface.co/Prior-Labs/TabPFN-v2-clf), [Prior Labs License 1.1](https://huggingface.co/Prior-Labs/TabPFN-v2-clf/blob/main/LICENSE.txt) and [version-specific limits](https://github.com/PriorLabs/TabPFN/blob/main/src/tabpfn/inference_config.py) reviewed 2026-12-14. V2 has a separate attribution-based license, unlike newer noncommercial weights. Internal benchmark only; no weights or trained derivatives distributed. If download requires authentication/acceptance, stop and report. Future production use requires license review and required notices. No automatic token provisioning or acceptance.

CPU context bounded at 1000 historical rows; nine score-result classes within v2 ten-class limit. 256 historical test rows per year. CatBoost, logistic and TabICLv2 refitted on exactly the same context and score grouping. Scores must not be compared directly against the earlier 3000/512, finer-group TabICL pilot. No production change.
