import os
import requests
import aiofiles
import aiohttp
import time
import asyncio

def check_path(path):
    """
    Проверяет существование и доступность директории для загрузки.
    
    Args:
        path (str): Путь к директории для проверки
        
    Returns:
        bool: True если директория существует и доступна, иначе False
    """
    res_check = True if os.path.isdir(path) == True else False
    return res_check

def upload_file(url, path, filename):
    """
    Синхронно загружает файл по URL и сохраняет его в указанную директорию.
    
    Args:
        url (str): URL адрес файла для загрузки
        path (str): Путь к директории для сохранения файла
        filename (str): Имя сохраняемого файла
    """
    if url is None or path is None or filename is None:
        return None
    # Полный путь к файлу
    file_path = os.path.join(path, filename)

    #Загрузка файла
    response = requests.get(url)  

    # Проверка на ошибки
    response.raise_for_status()  

    # Сохраняем файл
    with open(file_path, 'wb') as f:
        f.write(response.content)

async def async_upload_file(session, url, path, filename):
    """
    Асинхронно загружает файл по URL с использованием aiohttp и aiofiles.
    
    Args:
        session (aiohttp.ClientSession): Асинхронная HTTP сессия
        url (str): URL адрес файла для загрузки
        path (str): Путь к директории для сохранения файла
        filename (str): Имя сохраняемого файла
    """
    # СИНХРОННЫЕ ОПЕРАЦИИ 
    if url is None or path is None or filename is None:
        return None
   
    # Формирование пути 
    file_path = os.path.join(path, filename) 
    
    try:
        # === АСИНХРОННЫЕ ОПЕРАЦИИ ===
       
        # Асинхронный HTTP запрос
        async with session.get(url) as response:
            response.raise_for_status()
            
            # Асинхронное чтение контента
            content = await response.read()
            
            # Асинхронная запись файла
            async with aiofiles.open(file_path, 'wb') as f:
                await f.write(content)
        
    except Exception as e:
        print(f"Ошибка при загрузке {filename}: {e}")
        return None
    
async def async_upload_files(url, path, count):
    """
    Выполняет асинхронную загрузку нескольких файлов параллельно.
    
    Args:
        url (str): URL адрес файла для загрузки (одинаковый для всех файлов)
        path (str): Путь к директории для сохранения файлов
        count (int): Количество файлов для загрузки
        
    Returns:
        list: Список результатов загрузки каждого файла
    """
    # Создаем сессию aiohttp
    async with aiohttp.ClientSession() as session:
        # Создаем задачи для загрузки
        tasks = []
        for i in range(count):
            filename = f'file_async_{i}.jpg'
            task = async_upload_file(session, url, path, filename)
            tasks.append(task)
        
        # Запускаем все задачи одновременно и ждем завершения
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return results
    
def main():
    """
    Основная функция программы, выполняющая запуск синхронной и асинхронной загрузки.
    
    Функция:
    1. Проверяет существование директорий для загрузки
    2. Выполняет синхронную загрузку 5 файлов и замеряет время
    3. Выполняет асинхронную загрузку 5 файлов и замеряет время
    
    Note:
        Директории должны быть созданы заранее для успешного выполнения.
    """
    url = 'https://loremflickr.com/1280/720/kittens'
    
    path = 'D:\Python_edu\HomeWork6_acynh\download_hw6'
    path_async = 'D:\Python_edu\HomeWork6_acynh\download_hw6_async'
    if check_path(path) == True:
        print(f'Синхронная загрузка')
        time_start = time.time()
        for i in range(5):
            filename = f'file_{i}.jpg'
            upload_file(url, path, filename)
        time_end = time.time()

        print(f'Время выполнения синхронной загрузка: {time_end - time_start:.2f}')

    if check_path(path_async) == True:
        # Асинхронная загрузка
        print('Асинхронная загрузка')
        time_start = time.time()
        asyncio.run(async_upload_files(url, path_async, 5))
        time_end = time.time()
        print(f'Время выполнения асинхронной загрузки: {time_end - time_start:.2f}')


if __name__ == "__main__":
    main()


