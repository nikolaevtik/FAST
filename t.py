folder_system = {
    'My': ['Cartoons', 'Films', 'Series',],
    'Cartoons': ['Bolt (2008)', 'Ben 10 (2005)','Finding Nemo (2003)',],
    'Films': [
        'Joker (2019)', 'Wonka (2023)',
        'Gone Girl (2014)',
    ],
    'Series': [
        'Stranger Things (2016-2025)',
        'Fallout (2024-)',
        'Chernobyl (2019)',
    ],
}

def is_subfolder(folder_dict: dict, subfolder: str, folder: str):
    """Проверяет, является ли subfolder подпапкой folder"""
    
    def inner(subfolder: str, folder: str):
        # Проверяем, есть ли subfolder в списке подпапок для folder
        children = folder_dict.get(folder, [])
        return subfolder in children
    
    return inner(subfolder, folder)            
            
            
print(is_subfolder(
    folder_system,
    'Fallout (2024-)',
    'My',
))