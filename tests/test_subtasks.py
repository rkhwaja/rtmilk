from unittest.mock import patch

from pytest import mark

from rtmilk import CreateClient, CreateClientAsync


def task_response(name):
	created = '2022-09-28T01:52:58Z'
	task = {
		'id': 'task-id',
		'added': created,
		'completed': '',
		'deleted': '',
		'due': '',
		'start': '',
		'estimate': '',
		'has_due_time': '0',
		'has_start_time': '0',
		'postponed': '0',
		'priority': 'N',
	}
	series = {
		'id': 'series-id',
		'name': name,
		'created': created,
		'modified': created,
		'source': 'api',
		'url': '',
		'location_id': '',
		'participants': [],
		'notes': [],
		'tags': [],
		'task': [task],
	}
	return {'stat': 'ok', 'transaction': {'id': '1', 'undoable': '1'}, 'list': {'id': 'list-id', 'taskseries': [series]}}


def test_add_subtask():
	with patch('rtmilk.api_sync._CallSync', side_effect=[{'stat': 'ok', 'timeline': '1'}, task_response('parent'), task_response('child')]) as send:
		client = CreateClient('key', 'secret', 'token')
		parent = client.Add('parent')
		assert 'parent_task_id' not in send.call_args.args[0]
		child = client.Add('child', parent=parent)
		assert send.call_args.args[0]['parent_task_id'] == 'task-id'
		assert child.name.value == 'child'


@mark.asyncio
async def test_add_subtask_async():
	with patch('rtmilk.api_async._CallAsync', side_effect=[{'stat': 'ok', 'timeline': '1'}, task_response('parent'), task_response('child')]) as send:
		client = await CreateClientAsync('key', 'secret', 'token')
		parent = await client.AddAsync('parent')
		assert 'parent_task_id' not in send.call_args.args[0]
		child = await client.AddAsync('child', parent=parent)
		assert send.call_args.args[0]['parent_task_id'] == 'task-id'
		assert child.name.value == 'child'
