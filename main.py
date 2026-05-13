from analytics.file_manager import FileManager
from analytics.data_loader import DataLoader
from analytics.analyser import GpaAnalyser, DummyAnalyser
from analytics.result_saver import ResultSaver
from analytics.report import Report

def main():
    filename = 'students.csv'
    
   
    fm = FileManager(filename)
    try:
        fm.check_file()
    except FileNotFoundError as e:
        print(e)
        return
    fm.create_output_folder()

   
    dl = DataLoader(filename)
    dl.load()

   
    print("\n--- Running all analysers (Polymorphism) ---")
    analysers = [GpaAnalyser(dl.students), DummyAnalyser(dl.students)]
    for a in analysers:
        print(a) 
        a.analyse()
        a.print_results()

  
    print("\n--- Generating Final Report (Association) ---")
   
    active_analyser = analysers[0] 
    saver = ResultSaver(active_analyser.result, 'output/result.json')
    report = Report(active_analyser, saver)
    report.generate()

if __name__ == "__main__":
    main()
