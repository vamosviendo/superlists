deploy:
	 .venv/bin/ansible-playbook --user=vv -i superlists-staging.lilianamedela.com.ar, infra/deploy-playbook.yaml -vv

test-remote:
	TEST_SERVER=superlists-staging.lilianamedela.com.ar .venv/bin/pytest tests/functional