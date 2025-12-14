PYTHONPATH=src python3 run.py \
    --task fibonacci \
    --task_start_index 0 \
    --task_end_index 10 \
    --naive_run \
    --prompt_sample standard \
    --n_generate_sample 10 \
    ${@}
