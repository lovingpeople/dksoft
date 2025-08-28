import logging

# 로그 설정
logging.basicConfig(
	filename='log/dk_log.log', 
	level=logging.INFO, 
	format='[%(asctime)s][%(levelname)s:%(filename)s:%(lineno)s] %(message)s'
)


# 로그 기록
# logging.debug('Debug 메시지')
# logging.info('Info 메시지')
# logging.warning('Warning 메시지')
# logging.error('Error 메시지')
# logging.critical('Critical 메시지')

